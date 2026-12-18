from fastapi import FastAPI, HTTPException
from models import TemperatureMeasurement
from service import temperature_service

app = FastAPI(title="Inside Temperature API")


# POST: Receive inside temperature
@app.post("/api/measurements/inside/temperature", status_code=201)
def receive_temperature(measurement: TemperatureMeasurement):
    saved_measurement = temperature_service.save_measurement(measurement)
    return saved_measurement


# GET: Retrieve the latest inside temperature
@app.get("/api/measurements/inside/temperature/latest")
def get_latest_temperature():
    measurement = temperature_service.get_latest_measurement()

    if measurement is None:
        raise HTTPException(
            status_code=404,
            detail="No inside temperature measurement received yet"
        )

    return measurement