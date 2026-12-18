from pydantic import BaseModel, field_validator
from datetime import datetime
import math


class TemperatureMeasurement(BaseModel):
    deviceId: str
    type: str
    location: str
    value: float
    unit: str
    timestamp: datetime

    @field_validator("deviceId")
    @classmethod
    def validate_device_id(cls, value):
        if value.strip() == "":
            raise ValueError("deviceId cannot be empty")
        return value

    @field_validator("value")
    @classmethod
    def validate_value(cls, value):
        if math.isfinite(value) == False:
            raise ValueError("Temperature must be a finite number")
        if value < 0:
            raise ValueError("Inside temperature cannot be negative")
        return value

    @field_validator("unit")
    @classmethod
    def validate_unit(cls, value):
        if value != "°C":
            raise ValueError("Unit must be °C")
        return value

    @field_validator("type")
    @classmethod
    def validate_type(cls, value):
        if value != "temperature":
            raise ValueError("Type must be temperature")
        return value

    @field_validator("location")
    @classmethod
    def validate_location(cls, value):
        if value != "inside":
            raise ValueError("Location must be inside")
        return value

    @field_validator("timestamp")
    @classmethod
    def validate_timestamp_timezone(cls, value):
        if value.tzinfo is None or value.utcoffset() is None:
            raise ValueError("Timestamp must include timezone information")
        return value