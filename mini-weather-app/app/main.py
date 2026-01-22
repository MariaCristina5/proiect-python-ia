from fastapi import FastAPI, Query, UploadFile, File
from fastapi.staticfiles import StaticFiles
from collections import Counter
from pydantic import BaseModel
from typing import List
import numpy as np
from scipy import stats
import statistics

app = FastAPI()

# Servim pagina HTML
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# ------------------------------
#   MODELE
# ------------------------------

class TemperatureData(BaseModel):
    temperatures: List[float]

class ConvertData(BaseModel):
    value: float
    to_unit: str   # "C" sau "F"

# ------------------------------
#   ENDPOINT-URI
# ------------------------------

@app.get("/")
def home():
    return {"message": "Accesează /static/index.html pentru interfață vizuală"}

@app.post("/stats")
def temp_stats(data: TemperatureData):
    temps = data.temperatures
    return {
        "count": len(temps),
        "min": min(temps),
        "max": max(temps),
        "average": statistics.mean(temps)
    }

@app.post("/convert")
def convert_temperature(data: ConvertData):
    if data.to_unit.upper() == "F":
        converted = data.value * 9/5 + 32
    else:
        converted = (data.value - 32) * 5/9

    return {
        "original": data.value,
        "converted": converted,
        "unit": data.to_unit.upper()
    }

@app.get("/predict-weather")
def predict_weather(temp: float):
    """
    Predicție foarte simplă, explicabilă:
    - < 5 °C: "frig"
    - 5-20 °C: "rece"
    - 20-30 °C: "plăcut"
    - > 30 °C: "cald"
    """
    if temp < 5:
        prediction = "Va fi foarte frig."
    elif temp < 20:
        prediction = "Va fi rece."
    elif temp < 30:
        prediction = "Vreme plăcută."
    else:
        prediction = "Va fi cald."

    return {"temperature": temp, "prediction": prediction}