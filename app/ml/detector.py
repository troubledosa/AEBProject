from ultralytics import YOLO
import app.config as config


class PersonDetector:


    def __init__(self):

        self.model = YOLO(
            config.MODEL_PATH
        )

    

    def detect(self, frame):


        results = self.model.track(
            frame,
            persist=True,
            verbose=False,
            imgsz = 640,
            tracker = "bytetrack.yaml"
        )


        persons = []



        for result in results:


            boxes = result.boxes



            for box in boxes:



                class_id = int(
                    box.cls[0]
                )


                if class_id != config.PERSON_CLASS_ID:
                    continue



                confidence = float(
                    box.conf[0]
                )



                if confidence < config.CONFIDENCE_THRESHOLD:
                    continue



                x1, y1, x2, y2 = map(
                    int,
                    box.xyxy[0]
                )



                width = x2-x1

                height = y2-y1



                center_x = (
                    x1+x2
                )//2


                center_y = (
                    y1+y2
                )//2



                area = (
                    width*height
                )



                #
                # ID от ByteTrack
                #

                if box.id is not None:

                    person_id = int(
                        box.id[0]
                    )

                else:

                    person_id = -1



                persons.append({

                    "id": person_id,


                    "label":
                    "Person",


                    "bbox":
                    (
                        x1,
                        y1,
                        x2,
                        y2
                    ),


                    "center":
                    (
                        center_x,
                        center_y
                    ),


                    "area":
                    area,


                    "confidence":
                    confidence

                })


        return persons