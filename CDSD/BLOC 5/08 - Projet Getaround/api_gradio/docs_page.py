"""Page de documentation HTML commune aux deux API."""

DOCS_HTML = r"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><title>API de tarification GetAround</title>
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
<pre>{"prediction": [109.7]}</pre>


<h2>Utilisation</h2>
<pre>curl.exe -i -H "Content-Type: application/json" -X POST -d '{\"input\": [[\"Citroën\", 140411, 100, \"diesel\", \"black\", \"convertible\", true, true, false, false, true, true, true]]}' __BASE_URL__/predict</pre>
<pre>$json = '{"input": [["Citroën", 140411, 100, "diesel", "black", "convertible", true, true, false, false, true, true, true]]}'
[System.IO.File]::WriteAllText("$PWD\body.json", $json, (New-Object System.Text.UTF8Encoding $false))
curl.exe -i -H "Content-Type: application/json" -X POST --data-binary "@body.json" https://davidformation-api-gradio-getaround.hf.space/predict
</pre>
<pre>import requests
r = requests.post("__BASE_URL__/predict", json={"input": [["Citroën", 140411, 100, "diesel", "black",
                  "convertible", True, True, False, False, True, True, True]]})
print(r.json())</pre>
</body></html>"""


def render_docs(base_url: str) -> str:
    """Renvoie la page HTML avec l'URL du Space dans les exemples."""
    return DOCS_HTML.replace("__BASE_URL__", base_url.rstrip("/"))
