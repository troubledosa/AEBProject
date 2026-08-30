import cv2
import subprocess
import time


class VideoProcessor:

    def __init__(
        self,
        detector,
        risk_system,
        visualizer,
        brake_controller
    ):

        self.detector = detector
        self.risk_system = risk_system
        self.visualizer = visualizer
        self.brake_controller = brake_controller

    def process_frame(self, frame, fps=0):

        persons = self.detector.detect(frame)

        risk, ttc = self.risk_system.calculate_risk(
            persons,
            frame.shape[1]
        )

        status = self.brake_controller.decide(
            risk,
            ttc
        )

        frame = self.visualizer.draw(
            frame,
            persons,
            fps=fps,
            risk=risk,
            status=status
        )

        return (
            frame,
            persons,
            risk,
            status,
            ttc
        )

    def process_video(
        self,
        input_path,
        output_path
    ):

        start_time = time.time()

        cap = cv2.VideoCapture(input_path)

        if not cap.isOpened():
            print("Ошибка: не удалось открыть видео")
            return

        width = int(
            cap.get(cv2.CAP_PROP_FRAME_WIDTH)
        )

        height = int(
            cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
        )

        fps = cap.get(
            cv2.CAP_PROP_FPS
        )

        fourcc = cv2.VideoWriter_fourcc(
            *"mp4v"
        )

        temp_path = output_path.with_name(
            f"{output_path.stem}_temp.mp4"
        )

        out = cv2.VideoWriter(
            str(temp_path),
            fourcc,
            fps,
            (width, height)
        )

        while True:

            success, frame = cap.read()

            if not success:
                print("Видео завершено")
                break

            frame, persons, risk, status, ttc = self.process_frame(
                frame,
                fps=fps
            )

            out.write(frame)

        cap.release()
        out.release()

        processing_time = (
            time.time() - start_time
        )

        print(
            f"YOLO + video_processing: "
            f"{processing_time:.2f} sec"
        )

        ffmpeg_start = time.time()

        self.convert_to_web_video(
            temp_path,
            output_path
        )

        ffmpeg_time = (
            time.time() - ffmpeg_start
        )

        print(
            f"FFmpeg conversion: "
            f"{ffmpeg_time:.2f} sec"
        )

        temp_path.unlink()

    def convert_to_web_video(
        self,
        input_path,
        output_path
    ):

        command = [
            "ffmpeg",
            "-y",
            "-i", str(input_path),
            "-c:v", "libx264",
            "-pix_fmt", "yuv420p",
            str(output_path)
        ]

        subprocess.run(
            command,
            check=True
        )