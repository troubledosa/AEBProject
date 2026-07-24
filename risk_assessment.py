"""
risk_assessment.py

Оценка опасности дорожной ситуации.
"""


class RiskAssessment:

    def __init__(self):

        self.warning_threshold = 0.4
        self.brake_threshold = 0.7

        self.last_status = "SAFE"
        self.brake_counter = 0



    def calculate_risk(self, persons, frame_width):

        if len(persons) == 0:
            return 0, "SAFE"


        max_risk = 0


        for person in persons:


            risk = 0


            # 1. Размер объекта
            area = person["area"]


            if area > 30000:
                risk += 0.5

            elif area > 10000:
                risk += 0.3



            # 2. Положение объекта

            center_x = person["center"][0]


            if frame_width * 0.4 < center_x < frame_width * 0.6:
                risk += 0.3



            # 3. Уверенность модели

            if person["confidence"] > 0.8:
                risk += 0.2



            if risk > max_risk:
                max_risk = risk



        if max_risk >= self.brake_threshold:

            status = "BRAKE"
            self.brake_counter = 60


        elif max_risk >= self.warning_threshold:

            status = "WARNING"


        else:

            if self.brake_counter > 0:

                self.brake_counter -= 1
                status = "BRAKE"

            else:

                status = "SAFE"


        return max_risk, status