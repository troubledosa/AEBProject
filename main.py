import time

import cv2

import config
from detector import PersonDetector
from visualizer import Visualizer
from risk_assessment import RiskAssessment
from datetime import datetime

def main():

    detector = PersonDetector()
    visualizer = Visualizer()
    risk_system = RiskAssessment()

    log_file = open(
    f"logs/{config.VIDEO_NUMBER}_result.txt",
    "w",
    encoding="utf-8"
    )

    if config.USE_WEBCAM:
        cap = cv2.VideoCapture(config.CAMERA_ID)
    else:
        cap = cv2.VideoCapture(config.VIDEO_PATH)

    if not cap.isOpened():
        print("Ошибка: не удалось открыть видео")
        return

    print("Видео успешно открыто")

    previous_time = time.time()

    while True:

        success, frame = cap.read()

        if not success:
            print("Видео завершено")
            break

        current_time = time.time()

        fps = 1 / (current_time - previous_time)

        previous_time = current_time


        persons = detector.detect(frame)
        risk, status = risk_system.calculate_risk(
            persons,
            frame.shape[1]
        )

        frame = visualizer.draw(
            frame,
            persons,
            fps=fps,
            risk=risk,
            status=status
        )

        message = (
            f"{datetime.now()} | "
            f"Пешеходов: {len(persons)} | "
            f"Risk: {risk:.2f} | "
            f"Status: {status}"
        )


        print(message)

        log_file.write(message + "\n")  


        cv2.imshow(
            config.WINDOW_NAME,
            frame
        )


        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    log_file.close()
    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()