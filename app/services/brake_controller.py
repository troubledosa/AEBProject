class BrakeController:

    def __init__(self):

        self.warning_threshold = 0.4
        self.brake_threshold = 0.7

        self.ttc_warning = 3.0
        self.ttc_brake = 1.5

        self.brake_counter = 0
        self.brake_duration = 30

    def decide(
        self,
        risk,
        ttc=None
    ):

        if (
            ttc is not None
            and ttc <= self.ttc_brake
        ):

            self.brake_counter = (
                self.brake_duration
            )

            return "BRAKE"

        if risk >= self.brake_threshold:

            self.brake_counter = (
                self.brake_duration
            )

            return "BRAKE"

        if self.brake_counter > 0:

            self.brake_counter -= 1

            return "BRAKE"

        if (
            ttc is not None
            and ttc <= self.ttc_warning
        ):

            return "WARNING"

        if risk >= self.warning_threshold:

            return "WARNING"

        return "SAFE"