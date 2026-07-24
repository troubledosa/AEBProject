"""
visualizer.py

Модуль визуализации результатов работы системы AEB.
"""

import cv2
import config


class Visualizer:


    def get_status_color(self, status):
        """
        Выбор цвета в зависимости от уровня опасности.
        """

        if status == "BRAKE":
            return (0, 0, 255)      # красный

        elif status == "WARNING":
            return (0, 255, 255)    # жёлтый

        else:
            return (0, 255, 0)      # зелёный



    def draw_boxes(self, frame, persons, status="SAFE"):

        """
        Отрисовка рамок вокруг обнаруженных пешеходов.
        """

        color = self.get_status_color(status)


        for person in persons:

            x1, y1, x2, y2 = person["bbox"]

            confidence = person["confidence"]

            person_id = person["id"]


            text = f"ID:{person_id} | {confidence * 100:.1f}%"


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
                (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                config.FONT_SCALE,
                color,
                config.FONT_THICKNESS
            )


        return frame



    def draw_info(self, frame, persons, fps=0, risk=0, status="SAFE"):

        """
        Отображение информации о работе системы.
        """


        # Чёрный фон под информацию

        cv2.rectangle(
            frame,
            (10, 10),
            (330, 190),
            (0, 0, 0),
            -1
        )


        color = self.get_status_color(status)



        cv2.putText(
            frame,
            "AEB AI Prototype",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255,255,255),
            2
        )


        cv2.putText(
            frame,
            f"FPS: {fps:.1f}",
            (20, 75),
            cv2.FONT_HERSHEY_SIMPLEX,
            config.FONT_SCALE,
            (255,255,255),
            config.FONT_THICKNESS
        )


        cv2.putText(
            frame,
            f"Persons: {len(persons)}",
            (20, 105),
            cv2.FONT_HERSHEY_SIMPLEX,
            config.FONT_SCALE,
            (255,255,255),
            config.FONT_THICKNESS
        )


        cv2.putText(
            frame,
            f"Risk: {risk:.2f}",
            (20, 135),
            cv2.FONT_HERSHEY_SIMPLEX,
            config.FONT_SCALE,
            (255,255,255),
            config.FONT_THICKNESS
        )


        cv2.putText(
            frame,
            f"Status: {status}",
            (20, 170),
            cv2.FONT_HERSHEY_SIMPLEX,
            config.FONT_SCALE,
            color,
            config.FONT_THICKNESS
        )


        return frame



    def draw(self, frame, persons, fps=0, risk=0, status="SAFE"):

        """
        Главная функция визуализации.
        """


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
            status
        )


        return frame