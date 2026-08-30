from pathlib import Path

import cv2
import numpy as np
from fastapi import (
    APIRouter, 
    UploadFile, 
    File, 
    HTTPException, 
    Depends, 
    WebSocket, 
    WebSocketDisconnect
    )
from fastapi.responses import FileResponse
from app.services.video_processor import VideoProcessor
from app.dependencies import get_video_processor

router = APIRouter()

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


@router.post("/video/upload")
async def upload_video(file: UploadFile = File(...)):

    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="File name is missing"
        )

    if not file.filename.lower().endswith((".mp4", ".avi", ".mov")):
        raise HTTPException(
            status_code=400,
            detail="Unsupported video format"
        )

    file_path = UPLOAD_DIR / file.filename

    with file_path.open("wb") as buffer:
        while chunk := await file.read(1024*1024):
            buffer.write(chunk)

    return {
        "filename": file.filename,
        "path": str(file_path)
    }

@router.post("/video/process/{filename}")
def process_video(filename: str, processor: VideoProcessor = Depends(get_video_processor)):
    filename = Path(filename).name
    uploads_dir = Path("uploads")
    input_path = uploads_dir / filename

    outputs_dir = Path("outputs")
    output_path = outputs_dir / filename

    if not input_path.exists():
        raise HTTPException(
            status_code=404,
            detail="Video not found"
        )

    outputs_dir.mkdir(exist_ok=True)

    processor.process_video(
        input_path,
        output_path
    )

    return {
        "message": "Video processed successfully",
        "filename": filename,
        "path": str(output_path)
    }

@router.get("/video/result/{filename}")
def get_video_result(filename: str):
    filename = Path(filename).name
    output_path = Path("outputs") / filename

    if not output_path.exists():
        raise HTTPException(
            status_code=404,
            detail = "No video result"
        )

    return FileResponse(output_path, media_type="video/mp4")    

@router.websocket("/ws/webcam")
async def webcam_stream(websocket: WebSocket):

    await websocket.accept()

    print("Webcam client connected")

    processor = get_video_processor()

    try:
        while True:
            data = await websocket.receive_bytes()

            print(
                f"Received frame: "
                f"{len(data)} bytes"
            )

            np_array = np.frombuffer(
                data,
                dtype=np.uint8
            )

            frame = cv2.imdecode(
                np_array,
                cv2.IMREAD_COLOR
            )

            if frame is None:
                print("Failed to decode frame")

                continue

            print(
                f"Frame decoded: "
                f"{frame.shape}"
            )

        
            frame, persons, risk, status, ttc = processor.process_frame(
                frame,
                fps=0
            )

            if persons:

                for person in persons:

                    print(
                        f"Person "
                        f"ID={person['id']} "
                        f"BBOX={person['bbox']} "
                        f"conf="
                        f"{person['confidence']:.2f}"
                    )

            else:

                print("BBOX: none")

            print(
                f"Processed: "
                f"persons={len(persons)}, "
                f"risk={risk:.2f}, "
                f"status={status}, "
                f"ttc={ttc}"
            )

            success, encoded = cv2.imencode(
                ".jpg",
                frame
            )

            if not success:

                print(
                    "Failed to encode frame"
                )

                continue

            await websocket.send_bytes(
                encoded.tobytes()
            )

    except WebSocketDisconnect:

        print(
            "Webcam client disconnected"
        )