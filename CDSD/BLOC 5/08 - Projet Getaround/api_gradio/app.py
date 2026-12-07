"""API et interface Gradio de suggestion de prix de location GetAround."""
from pathlib import Path
from typing import Any, Dict, List, Union
import json
import gradio as gr
import joblib
import pandas as pd
import spaces
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

FEATURES = [
    "model_key", "mileage", "engine_power", "fuel", "paint_color", "car_type",
    "private_parking_available", "has_gps", "has_air_conditioning", "automatic_car",
    "has_getaround_connect", "has_speed_regulator", "winter_tires",
]
BOOL = [
    "private_parking_available", "has_gps", "has_air_conditioning", "automatic_car",
    "has_getaround_connect", "has_speed_regulator", "winter_tires",
]

model = joblib.load(Path(__file__).parent / "model.joblib")

fastapi_app = FastAPI(
    title="API de tarification GetAround",
    version="1.0.0",
    docs_url="/swagger",
    redoc_url=None,
)


class PredictRequest(BaseModel):
    input: List[Union[List[Any], Dict[str, Any]]]


class PredictResponse(BaseModel):
    prediction: List[float]



def predict_rows(raw_input: List[Union[List[Any], Dict[str, Any]]]) -> List[float]:
    rows = [dict(zip(FEATURES, r)) if isinstance(r, list) else r for r in raw_input]
    X = pd.DataFrame(rows)[FEATURES]
    X[BOOL] = X[BOOL].astype(int)
    return [round(float(p), 2) for p in model.predict(X)]


MODEL_INFO = json.loads((Path(__file__).parent / "model_info.json").read_text(encoding="utf-8"))

@fastapi_app.get("/health")         
def health():
    return {"status": "ok", "model": type(model.named_steps["model"]).__name__, **MODEL_INFO}

@fastapi_app.post("/predict", response_model=PredictResponse)
def predict(request: PredictRequest):
    return {"prediction": predict_rows(request.input)}

from docs_page import render_docs

BASE_URL = "https://davidformation-api-gradio-getaround.hf.space"


@fastapi_app.get("/docs", response_class=HTMLResponse, include_in_schema=False)
def docs():
    return render_docs(BASE_URL)

@spaces.GPU
def predict_from_ui(
    model_key: str, mileage: int, engine_power: int, fuel: str, paint_color: str, car_type: str,
    private_parking_available: bool, has_gps: bool, has_air_conditioning: bool,
    automatic_car: bool, has_getaround_connect: bool, has_speed_regulator: bool, winter_tires: bool,
) -> str:
    row = [
        model_key, int(mileage), int(engine_power), fuel, paint_color, car_type,
        bool(private_parking_available), bool(has_gps), bool(has_air_conditioning),
        bool(automatic_car), bool(has_getaround_connect), bool(has_speed_regulator), bool(winter_tires),
    ]
    price = predict_rows([row])[0]
    return f"{price:.2f} EUR / jour"


with gr.Blocks(title="API de tarification GetAround") as demo:
    gr.Markdown("# Estimation de prix GetAround\nAccès API : `POST /predict`, documentation HTML sur `/docs`, OpenAPI sur `/swagger`.")
    with gr.Row():
        model_key = gr.Textbox(label="model_key", value="Citroën")
        mileage = gr.Number(label="mileage (km)", value=140411, precision=0)
        engine_power = gr.Number(label="engine_power (hp)", value=100, precision=0)
    with gr.Row():
        fuel = gr.Dropdown(label="fuel", choices=["diesel", "petrol", "hybrid_petrol", "electro"], value="diesel")
        paint_color = gr.Textbox(label="paint_color", value="black")
        car_type = gr.Textbox(label="car_type", value="convertible")
    with gr.Row():
        p_park = gr.Checkbox(label="private_parking_available", value=True)
        p_gps = gr.Checkbox(label="has_gps", value=True)
        p_ac = gr.Checkbox(label="has_air_conditioning", value=False)
        p_auto = gr.Checkbox(label="automatic_car", value=False)
        p_conn = gr.Checkbox(label="has_getaround_connect", value=True)
        p_reg = gr.Checkbox(label="has_speed_regulator", value=True)
        p_win = gr.Checkbox(label="winter_tires", value=True)
    btn = gr.Button("Estimer le prix", variant="primary")
    output = gr.Textbox(label="Prix journalier estimé")
    btn.click(
        fn=predict_from_ui,
        inputs=[model_key, mileage, engine_power, fuel, paint_color, car_type,
                p_park, p_gps, p_ac, p_auto, p_conn, p_reg, p_win],
        outputs=output,
    )



if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=7860,
        ssr_mode=False,
        prevent_thread_lock=True,
        app_kwargs={"docs_url": "/swagger", "redoc_url": None},
    )
    wanted = {"/health", "/predict", "/docs"}
    custom = [r for r in fastapi_app.routes if getattr(r, "path", None) in wanted]
    demo.app.router.routes[0:0] = custom
    demo.block_thread()
