"""API de suggestion de prix de location GetAround."""
from pathlib import Path
from typing import Any, Dict, List, Union
import json
import joblib
import pandas as pd
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

FEATURES = ["model_key", "mileage", "engine_power", "fuel", "paint_color", "car_type",
            "private_parking_available", "has_gps", "has_air_conditioning", "automatic_car",
            "has_getaround_connect", "has_speed_regulator", "winter_tires"]
BOOL = ["private_parking_available", "has_gps", "has_air_conditioning", "automatic_car",
        "has_getaround_connect", "has_speed_regulator", "winter_tires"]

model = joblib.load(Path(__file__).parent / "model.joblib")

app = FastAPI(title="API de tarification GetAround", version="1.0.0", docs_url="/swagger", redoc_url=None)


class PredictRequest(BaseModel):
    input: List[Union[List[Any], Dict[str, Any]]]


class PredictResponse(BaseModel):
    prediction: List[float]


MODEL_INFO = json.loads((Path(__file__).parent / "model_info.json").read_text(encoding="utf-8"))

@app.get("/health")          
def health():
    return {"status": "ok", "model": type(model.named_steps["model"]).__name__, **MODEL_INFO}

@app.post("/predict", response_model=PredictResponse)
def predict(request: PredictRequest):
    rows = [dict(zip(FEATURES, r)) if isinstance(r, list) else r for r in request.input]
    X = pd.DataFrame(rows)[FEATURES]
    X[BOOL] = X[BOOL].astype(int)
    return {"prediction": [round(float(p), 2) for p in model.predict(X)]}

from docs_page import render_docs

BASE_URL = "https://davidformation-api-getaround.hf.space"

@app.get("/docs", response_class=HTMLResponse, include_in_schema=False)
def docs():
    return render_docs(BASE_URL)



@app.get("/", include_in_schema=False)
def root():
    return {"message": "API de tarification GetAround — regardez /docs"}


