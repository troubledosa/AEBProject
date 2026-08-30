let uploadedFilename = null;

let webcamStream = null;
let webcamSocket = null;
let webcamRunning = false;
let processingFrame = false;

const fileInput = document.getElementById("videoFile");

const dropZone = document.getElementById("dropZone");

const selectedFile = document.getElementById("selectedFile");

const uploadResult = document.getElementById("uploadResult");

const processResult = document.getElementById("processResult");
const processButton = document.getElementById("processButton");
const processButtonText = document.getElementById("processButtonText");

const resultVideo = document.getElementById("resultVideo");
const videoPlaceholder = document.getElementById("videoPlaceholder");
const resultStatus = document.getElementById("resultStatus");

const webcamVideo = document.getElementById("webcamVideo");
const captureCanvas = document.getElementById("captureCanvas");
const startWebcamButton = document.getElementById("startWebcamButton");
const stopWebcamButton = document.getElementById("stopWebcamButton");
const webcamStatus = document.getElementById("webcamStatus");
const webcamMessage = document.getElementById("webcamMessage");


function showVideoMode() {
    stopWebcam();

    document.getElementById("videoMode").style.display = "block";
    document.getElementById("webcamMode").style.display = "none";

    document.getElementById("videoModeButton").classList.add("active");
    document.getElementById("webcamModeButton").classList.remove("active");
}


function showWebcamMode() {
    document.getElementById("videoMode").style.display = "none";
    document.getElementById("webcamMode").style.display = "block";

    document.getElementById("videoModeButton").classList.remove("active");
    document.getElementById("webcamModeButton").classList.add("active");
}


fileInput.addEventListener("change", () => {
    if (!fileInput.files.length) {
        return;
    }

    handleSelectedFile(fileInput.files[0]);
});


function handleSelectedFile(file) {
    uploadedFilename = null;
    processButton.disabled = true;

    uploadResult.className = "message";
    uploadResult.textContent = "";

    processResult.className = "message";
    processResult.textContent = "";

    selectedFile.textContent = `Selected: ${file.name}`;

    uploadVideo(file);
}


dropZone.addEventListener("dragover", (event) => {
    event.preventDefault();
    dropZone.classList.add("dragover");
});


dropZone.addEventListener("dragleave", () => {
    dropZone.classList.remove("dragover");
});


dropZone.addEventListener("drop", (event) => {
    event.preventDefault();
    dropZone.classList.remove("dragover");

    const files = event.dataTransfer.files;

    if (!files.length) {
        return;
    }

    const file = files[0];

    fileInput.files = files;

    handleSelectedFile(file);
});


async function uploadVideo(file) {
    if (!file) {
        uploadResult.className = "message error";
        uploadResult.textContent = "Please select a video";
        return;
    }

    const allowedExtensions = [".mp4", ".avi", ".mov"];
    const filename = file.name.toLowerCase();

    const validFormat = allowedExtensions.some(
        extension => filename.endsWith(extension)
    );

    if (!validFormat) {
        uploadResult.className = "message error";
        uploadResult.textContent =
            "Unsupported video format. Use MP4, AVI or MOV.";
        return;
    }

    uploadResult.className = "message";
    uploadResult.textContent = "Uploading video...";

    const formData = new FormData();
    formData.append("file", file);

    try {
        const response = await fetch("/video/upload", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            uploadResult.className = "message error";
            uploadResult.textContent =
                data.detail || "Upload failed";
            return;
        }

        uploadedFilename = data.filename;

        uploadResult.className = "message success";
        uploadResult.textContent =
            "Video uploaded successfully";

        processButton.disabled = false;

    } catch (error) {
        uploadResult.className = "message error";
        uploadResult.textContent =
            `Upload failed: ${error.message}`;

        console.error(error);
    }
}


async function processVideo() {
    if (!uploadedFilename) {
        processResult.className = "message error";
        processResult.textContent = "Upload a video first";
        return;
    }

    processButton.disabled = true;
    processButtonText.textContent = "Processing...";

    processResult.className = "message";
    processResult.textContent =
        "AI is processing the video. Please wait...";

    resultStatus.className = "result-status processing";
    resultStatus.textContent = "Processing";

    try {
        const response = await fetch(
            `/video/process/${encodeURIComponent(uploadedFilename)}`,
            {
                method: "POST"
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                data.detail || "Processing failed"
            );
        }

        processResult.className = "message success";
        processResult.textContent =
            "Video processed successfully";

        resultStatus.className = "result-status ready";
        resultStatus.textContent = "Ready";

        resultVideo.src =
            `/video/result/${encodeURIComponent(data.filename)}`;

        resultVideo.classList.add("visible");
        videoPlaceholder.style.display = "none";

        resultVideo.load();

    } catch (error) {
        processResult.className = "message error";
        processResult.textContent =
            `Processing failed: ${error.message}`;

        resultStatus.className = "result-status";
        resultStatus.textContent = "Error";

        console.error(error);

    } finally {
        processButton.disabled = false;
        processButtonText.textContent = "Process video";
    }
}


async function startWebcam() {
    if (webcamRunning) {
        return;
    }

    webcamMessage.className = "message";
    webcamMessage.textContent = "Starting camera...";

    try {
        webcamStream = await navigator.mediaDevices.getUserMedia({
            video: {
                width: {
                    ideal: 640
                },
                height: {
                    ideal: 480
                }
            },
            audio: false
        });

        webcamVideo.srcObject = webcamStream;

        await webcamVideo.play();

        const width = webcamVideo.videoWidth || 640;

        const height = webcamVideo.videoHeight || 480;

        captureCanvas.width = width;
        captureCanvas.height = height;

        webcamCanvas.width = width;
        webcamCanvas.height = height;

        webcamRunning = true;

        startWebcamButton.disabled = true;
        stopWebcamButton.disabled = false;

        webcamStatus.className =
            "result-status ready";

        webcamStatus.textContent =
            "Camera active";

        webcamMessage.className =
            "message success";

        webcamMessage.textContent =
            "Camera started";

        connectWebcamSocket();

    } catch (error) {
        webcamMessage.className =
            "message error";

        webcamMessage.textContent =
            `Camera error: ${error.message}`;

        console.error(error);
    }
}


function connectWebcamSocket() {
    const protocol =
        window.location.protocol === "https:"
            ? "wss:"
            : "ws:";

    const wsUrl =
        `${protocol}//${window.location.host}/ws/webcam`;

    webcamSocket = new WebSocket(wsUrl);
    webcamSocket.binaryType = "blob";

    webcamSocket.onopen = () => {
        console.log("WebSocket connected");
        sendWebcamFrame();
    };

    webcamSocket.onmessage = (event) => {
        processingFrame = false;

        const image = new Image();

        image.onload = () => {
            const context =
                webcamCanvas.getContext("2d");

            context.drawImage(
                image,
                0,
                0,
                webcamCanvas.width,
                webcamCanvas.height
            );

            URL.revokeObjectURL(image.src);

            if (webcamRunning) {
                sendWebcamFrame();
            }
        };

        image.src =
            URL.createObjectURL(event.data);
    };

    webcamSocket.onerror = (error) => {
        console.error(
            "WebSocket error:",
            error
        );

        webcamMessage.className =
            "message error";

        webcamMessage.textContent =
            "WebSocket connection error";
    };

    webcamSocket.onclose = () => {
        console.log("WebSocket disconnected");
    };
}


function sendWebcamFrame() {
    if (
        !webcamRunning ||
        !webcamSocket ||
        webcamSocket.readyState !== WebSocket.OPEN ||
        processingFrame
    ) {
        return;
    }

    processingFrame = true;

    const context =
        captureCanvas.getContext("2d");

    context.drawImage(
        webcamVideo,
        0,
        0,
        captureCanvas.width,
        captureCanvas.height
    );

    captureCanvas.toBlob(
        (blob) => {
            if (
                blob &&
                webcamSocket.readyState === WebSocket.OPEN
            ) {
                webcamSocket.send(blob);
            } else {
                processingFrame = false;
            }
        },
        "image/jpeg",
        0.7
    );
}


function stopWebcam() {
    webcamRunning = false;
    processingFrame = false;

    if (webcamSocket) {
        webcamSocket.close();
        webcamSocket = null;
    }

    if (webcamStream) {
        webcamStream
            .getTracks()
            .forEach(track => track.stop());

        webcamStream = null;
    }

    webcamVideo.srcObject = null;

    startWebcamButton.disabled = false;
    stopWebcamButton.disabled = true;

    webcamStatus.className = "result-status";
    webcamStatus.textContent = "Camera off";

    webcamMessage.className = "message";
    webcamMessage.textContent = "";
}


resultVideo.addEventListener("error", () => {
    processResult.className =
        "message error";

    processResult.textContent =
        "Unable to play the processed video.";

    console.error(
        "Video playback error:",
        resultVideo.error
    );
});

