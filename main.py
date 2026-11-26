
from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
from pathlib import Path

app = FastAPI()

sensor_status = 0

class SensorData(BaseModel):
    detected: int

@app.get("/")
def home():
    return FileResponse(Path(__file__).resolve().parent.parent / "index.html")

@app.get("/sensor")
def get_sensor():
    return {"detected": sensor_status}

@app.get("/toggle")
def toggle_sensor():
    global sensor_status
    sensor_status = 1 - sensor_status
    return {"detected": sensor_status}

@app.post("/sensor/update")
def update_sensor(data: SensorData):
    global sensor_status
    sensor_status = data.detected
    return {"detected": sensor_status}
