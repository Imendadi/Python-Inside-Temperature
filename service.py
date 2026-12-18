from models import TemperatureMeasurement


class TemperatureService:
    def __init__(self):
        self.latest_measurement = None

    def save_measurement(self, measurement: TemperatureMeasurement):
        self.latest_measurement = measurement
        return self.latest_measurement

    def get_latest_measurement(self):
        return self.latest_measurement


temperature_service = TemperatureService()