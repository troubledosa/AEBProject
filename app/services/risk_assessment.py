from collections import defaultdict, deque


class RiskAssessment:

    def __init__(self):

        self.area_history = defaultdict(
            lambda: deque(maxlen=5)
        )

        self.smoothed_risk = 0.0
        self.alpha = 0.35

    def calculate_risk(
        self,
        persons,
        frame_width
    ):

        if not persons:

            self.smoothed_risk *= 0.7

            if self.smoothed_risk < 0.05:
                self.smoothed_risk = 0.0

            return round(self.smoothed_risk, 2), None

        max_risk = 0.0
        min_ttc = None

        for person in persons:

            person_id = person["id"]
            area = person["area"]
            center_x = person["center"][0]
            confidence = person["confidence"]

            risk = 0.0
            ttc = None

            # Размер объекта

            if area >= 60000:
                risk += 0.45

            elif area >= 30000:
                risk += 0.35

            elif area >= 15000:
                risk += 0.25

            elif area >= 7000:
                risk += 0.10

            else:
                risk += 0.03

            # Положение относительно центра кадра

            center_distance = abs(
                center_x - frame_width / 2
            )

            normalized_distance = (
                center_distance /
                (frame_width / 2)
            )

            if normalized_distance < 0.15:
                risk += 0.10

            elif normalized_distance < 0.30:
                risk += 0.05

            # История размера объекта

            history = self.area_history[person_id]

            if len(history) >= 2:

                previous_area = history[-1]

                if previous_area > 0:

                    growth_rate = (
                        area - previous_area
                    ) / previous_area

                    # Приближение

                    if growth_rate > 0.30:
                        risk += 0.25

                    elif growth_rate > 0.15:
                        risk += 0.15

                    elif growth_rate > 0.05:
                        risk += 0.05

                    # Приближённый TTC

                    if growth_rate > 0.05:

                        ttc = 1.0 / growth_rate

                        if min_ttc is None:
                            min_ttc = ttc
                        else:
                            min_ttc = min(
                                min_ttc,
                                ttc
                            )

            history.append(area)

            # Уверенность YOLO

            if confidence < 0.50:
                risk *= 0.70

            elif confidence < 0.65:
                risk *= 0.85

            # TTC

            if ttc is not None:

                if ttc < 1.0:
                    risk += 0.30

                elif ttc < 1.5:
                    risk += 0.25

                elif ttc < 2.0:
                    risk += 0.15

                elif ttc < 3.0:
                    risk += 0.05

            risk = min(risk, 1.0)

            max_risk = max(
                max_risk,
                risk
            )

        # Сглаживание

        self.smoothed_risk = (
            self.alpha * max_risk
            +
            (1 - self.alpha)
            * self.smoothed_risk
        )

        # Быстрое повышение риска
        # при действительно опасной ситуации

        if max_risk >= 0.85:

            self.smoothed_risk = max(
                self.smoothed_risk,
                0.75
            )

        return (
            round(
                min(self.smoothed_risk, 1.0),
                2
            ),
            round(min_ttc, 2)
            if min_ttc is not None
            else None
        )