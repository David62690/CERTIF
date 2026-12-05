"""API et interface Gradio de suggestion de prix de location GetAround."""
from pathlib import Path
from typing import Any, Dict, List, Union

import gradio as gr
import joblib
import pandas as pd
import spaces
import uvicorn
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


@fastapi_app.get("/health")
def health():
    return {"status": "ok", "model": type(model.named_steps["model"]).__name__}


@fastapi_app.post("/predict", response_model=PredictResponse)
def predict(request: PredictRequest):
    return {"prediction": predict_rows(request.input)}


DOCS_HTML = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>API de tarification GetAround</title>
<style>
body{font-family:Arial,Helvetica,sans-serif;max-width:860px;margin:40px auto;padding:0 16px;color:#0F2A3F;line-height:1.5}
h1{margin-bottom:4px} h2{margin-top:36px;border-bottom:1px solid #dde3e8;padding-bottom:4px}
code,pre{background:#f1f4f7;border-radius:4px} code{padding:1px 5px} pre{padding:12px;overflow-x:auto}
table{border-collapse:collapse;width:100%} th,td{border:1px solid #dde3e8;padding:6px 10px;text-align:left}
.m{background:#1F8A8A;color:#fff;padding:2px 8px;border-radius:4px;font-weight:bold}
</style></head><body>
<h1>API de tarification GetAround</h1>
<p>Suggère un <b>prix de location journalier (EUR)</b> pour une voiture, en se basant sur ses caractéristiques. Modèle : pipeline scikit-learn suivi avec MLflow.</p>

<h2>Endpoints</h2>
<table>
<tr><th>Method</th><th>Path</th><th>Description</th></tr>
<tr><td><span class="m">POST</span></td><td><code>/predict</code></td><td>Renvoie une prédiction de prix par ligne d'entrée</td></tr>
<tr><td>GET</td><td><code>/health</code></td><td>Service status</td></tr>
<tr><td>GET</td><td><code>/docs</code></td><td>Cette page</td></tr>
<tr><td>GET</td><td><code>/swagger</code></td><td>Interface OpenAPI interactive</td></tr>
</table>

<h2>POST /predict</h2>
<p><b>Entrée</b> : Objet JSON contenant une clé <code>input</code>, laquelle correspond à une liste de lignes. Chaque ligne est une liste composée des 13 caractéristiques, <b>dans cet ordre</b>
(ou un objet utilisant les noms des caractéristiques comme clés) :</p>
<table>
<tr><th>#</th><th>Feature</th><th>Type</th><th>Exemple</th></tr>
<tr><td>1</td><td>model_key</td><td>string</td><td>"Citroën"</td></tr>
<tr><td>2</td><td>mileage</td><td>integer (km)</td><td>140411</td></tr>
<tr><td>3</td><td>engine_power</td><td>integer (hp)</td><td>100</td></tr>
<tr><td>4</td><td>fuel</td><td>string (diesel, petrol, hybrid_petrol, electro)</td><td>"diesel"</td></tr>
<tr><td>5</td><td>paint_color</td><td>string</td><td>"black"</td></tr>
<tr><td>6</td><td>car_type</td><td>string</td><td>"convertible"</td></tr>
<tr><td>7-13</td><td>private_parking_available, has_gps, has_air_conditioning, automatic_car, has_getaround_connect, has_speed_regulator, winter_tires</td><td>boolean</td><td>true / false</td></tr>
</table>
<p><b>Exemple requête</b></p>
<pre>{"input": [["Citroën", 140411, 100, "diesel", "black", "convertible",
            true, true, false, false, true, true, true]]}</pre>
<p><b>Sortie</b> : objet JSON contenant une clé <code>prediction</code> : une liste des prix quotidiens prédits en EUR, dans le même ordre que les lignes en entrée.</p>
<pre>{"prediction": [112.34]}</pre>

<h2>Utilisation</h2>
<pre>curl -i -H "Content-Type: application/json" -X POST \\
  -d '{"input": [["Citroën", 140411, 100, "diesel", "black", "convertible", true, true, false, false, true, true, true]]}' \\
  https://davidformation-api-gradio-getaround.hf.space/predict</pre>
<pre>import requests
r = requests.post("https://davidformation-api-gradio-getaround.hf.space/predict", json={"input": [["Citroën", 140411, 100, "diesel", "black",
                  "convertible", True, True, False, False, True, True, True]]})
print(r.json())</pre>
</body></html>"""


@fastapi_app.get("/docs", response_class=HTMLResponse, include_in_schema=False)
def docs():
    return DOCS_HTML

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
