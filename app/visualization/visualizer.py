import cv2
import app.config as config


class Visualizer:

    def get_status_color(self, status):

        if status == "BRAKE":
            return (0, 0, 255)

        elif status == "WARNING":
            return (0, 255, 255)

        else:
            return (0, 255, 0)

    def draw_boxes(
        self,
        frame,
        persons,
        status="SAFE"
    ):

        color = self.get_status_color(
            status
        )

        for person in persons:

            x1, y1, x2, y2 = person["bbox"]

            confidence = person["confidence"]

            person_id = person["id"]

            text = (
                f"ID:{person_id} | "
                f"{confidence * 100:.1f}%"
            )

            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                color,
                config.BOX_THICKNESS
            )

            cv2.putText(
                frame,
                text,
                (x1, max(y1 - 10, 20)),
                cv2.FONT_HERSHEY_SIMPLEX,
                config.FONT_SCALE,
                color,
                config.FONT_THICKNESS
            )

        return frame

    def draw_info(
        self,
        frame,
        persons,
        fps=0,
        risk=0,
        status="SAFE",
        ttc=None
    ):

        color = self.get_status_color(
            status
        )

        cv2.rectangle(
            frame,
            (10, 10),
            (235, 145),
            (0, 0, 0),
            -1
        )

        cv2.putText(
            frame,
            "AEB AI",
            (20, 35),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            (255, 255, 255),
            1
        )

        cv2.putText(
            frame,
            f"FPS: {fps:.1f}",
            (20, 58),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (255, 255, 255),
            1
        )

        cv2.putText(
            frame,
            f"Persons: {len(persons)}",
            (20, 80),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (255, 255, 255),
            1
        )

        cv2.putText(
            frame,
            f"Risk: {risk:.2f}",
            (20, 102),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (255, 255, 255),
            1
        )

        if ttc is not None:

            ttc_text = f"TTC: {ttc:.2f}s"

        else:

            ttc_text = "TTC: --"

        cv2.putText(
            frame,
            ttc_text,
            (20, 124),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (255, 255, 255),
            1
        )

        cv2.putText(
            frame,
            status,
            (135, 102),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            color,
            1
        )

        return frame

    def draw(
        self,
        frame,
        persons,
        fps=0,
        risk=0,
        status="SAFE",
        ttc=None
    ):

        frame = self.draw_boxes(
            frame,
            persons,
            status
        )

        frame = self.draw_info(
            frame,
            persons,
            fps,
            risk,
            status,
            ttc
        )

        return frame