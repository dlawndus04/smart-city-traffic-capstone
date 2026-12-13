"""
Part 3 - Task 6.3: a small API that serves the traffic-volume model.
Run it from the part3_machine_learning folder:
    uvicorn deployment.app:app --reload
"""
import logging

import joblib
import numpy as np
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

logger = logging.getLogger(__name__)

MODEL_FILE = "models/traffic_model.joblib"
WEATHER_TYPES = ["Clear", "Clouds", "Drizzle", "Fog", "Haze", "Mist",
                 "Rain", "Smoke", "Snow", "Squall", "Thunderstorm"]

model = joblib.load(MODEL_FILE)
FEATURES = list(model.feature_names_in_)      # the column order the model was trained on
logger.info(f"Loaded {MODEL_FILE}")

app = FastAPI(title="I-94 traffic prediction API")


class TrafficRequest(BaseModel):
    date_time: str            # e.g. "2018-10-15 08:00"
    weather: str = "Clear"
    temp_c: float = 10.0
    is_holiday: int = 0


def make_features(request):
    # Build the same 27 features as in training, for one hour
    when = pd.Timestamp(request.date_time)
    row = {
        "hour": when.hour,
        "day_of_week": when.dayofweek,
        "month": when.month,
        "is_weekend": int(when.dayofweek >= 5),
        "is_holiday": request.is_holiday,
        "hour_sin": np.sin(2 * np.pi * when.hour / 24),
        "hour_cos": np.cos(2 * np.pi * when.hour / 24),
        "day_sin": np.sin(2 * np.pi * when.dayofweek / 7),
        "day_cos": np.cos(2 * np.pi * when.dayofweek / 7),
        "temp_c": request.temp_c,
        "rain_1h": 0.0,
        "snow_1h": 0.0,
        "clouds_all": 20,
        "is_rain": int(request.weather in ["Rain", "Drizzle", "Thunderstorm"]),
        "is_snow": int(request.weather == "Snow"),
        "is_low_visibility": int(request.weather in ["Mist", "Fog", "Haze", "Smoke"]),
    }
    for weather in WEATHER_TYPES:
        row[f"weather_{weather}"] = int(request.weather == weather)
    return pd.DataFrame([row])[FEATURES]


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict")
def predict(request: TrafficRequest):
    if request.weather not in WEATHER_TYPES:
        logger.warning(f"Rejected request with unknown weather '{request.weather}'")
        raise HTTPException(status_code=400, detail=f"weather must be one of {WEATHER_TYPES}")
    try:
        features = make_features(request)
    except ValueError:
        logger.warning(f"Rejected request with invalid date '{request.date_time}'")
        raise HTTPException(status_code=400, detail="date_time must look like 2018-10-15 08:00")
    volume = model.predict(features)[0]
    logger.info(f"Prediction for {request.date_time}, {request.weather}: {volume:.0f}")
    return {"date_time": request.date_time, "weather": request.weather,
            "predicted_traffic_volume": round(volume)}
