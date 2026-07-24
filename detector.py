from ultralytics import YOLO

import config


class PersonDetector:
    """
    Класс для обнаружения пешеходов.
    """

    def __init__(self):
        self.model = YOLO(config.MODEL_PATH)

    def detect(self, frame):
        results = self.model(
            frame,
            verbose=False
        )

        persons = []

        person_id = 0

        for result in results:

            for box in result.boxes:

                class_id = int(box.cls[0])
                confidence = float(box.conf[0])

                if class_id != config.PERSON_CLASS_ID:
                    continue

                # Отбрасываем слабые детекции
                if confidence < config.CONFIDENCE_THRESHOLD:
                    continue

                x1, y1, x2, y2 = map(int, box.xyxy[0])

                width = x2 - x1
                height = y2 - y1

                center_x = x1 + width // 2
                center_y = y1 + height // 2

                area = width * height

                persons.append({

                    "id": person_id,

                    "label": "Person",

                    "class_id": class_id,

                    "bbox": (x1, y1, x2, y2),

                    "center": (center_x, center_y),

                    "width": width,

                    "height": height,

                    "area": area,

                    "confidence": confidence

                })

                person_id += 1

        return persons