from pathlib import Path

import gradio as gr
import pandas as pd
import plotly.express as px
import spaces

NIGHT, TEAL, ORANGE = "#0F2A3F", "#1F8A8A", "#F28C28"
DATA = Path(__file__).parent / "data" / "get_around_delay_analysis.xlsx"

rentals = pd.read_excel(DATA, sheet_name="rentals_data")
prev = rentals[["rental_id", "delay_at_checkout_in_minutes"]].rename(
    columns={"rental_id": "previous_ended_rental_id", "delay_at_checkout_in_minutes": "previous_delay"})
pairs = rentals.merge(prev, on="previous_ended_rental_id", how="inner")
pairs["delta"] = pairs.time_delta_with_previous_rental_in_minutes
pairs["wait"] = pairs.previous_delay - pairs.delta
pairs["problem"] = pairs.wait > 0

N_TOTAL = len(rentals)
N_ENDED = int((rentals.state == "ended").sum())
N_PROBLEMS = int(pairs.problem.sum())
SCOPES = {"Toutes": None, "Connect uniquement": "connect", "Mobile uniquement": "mobile"}
CMAP = {"Toutes": NIGHT, "Connect uniquement": TEAL, "Mobile uniquement": ORANGE}


def blocked_for(T, scope):
    s = pairs if SCOPES[scope] is None else pairs[pairs.checkin_type == SCOPES[scope]]
    return s[s.delta < T]


rows = []
for sc in SCOPES:
    for T in range(0, 721, 15):
        b = blocked_for(T, sc)
        rows.append(dict(périmètre=sc, seuil=T, ca=(b.state == "ended").sum() / N_ENDED * 100,
                         résolus=b.problem.sum() / N_PROBLEMS * 100))
SIM = pd.DataFrame(rows)

ended = rentals[(rentals.state == "ended") & rentals.delay_at_checkout_in_minutes.notna()]
d = ended.delay_at_checkout_in_minutes
FIG_DELAY = px.histogram(ended.assign(retard=d.clip(-300, 300)), x="retard", color="checkin_type", barmode="overlay", nbins=60,
                         color_discrete_map={"mobile": ORANGE, "connect": TEAL}, opacity=.7,
                         title="Retard au check-out (min, tronqué à ±300)")
pb = pairs[pairs.problem]
FIG_WAIT = px.histogram(pb.assign(attente=pb.wait.clip(upper=240)), x="attente", nbins=40, color_discrete_sequence=[ORANGE],
                        title="Attente du conducteur suivant (min, tronqué à 240)")
canc = pairs.groupby("problem").state.apply(lambda s: (s == "canceled").mean() * 100)
SUMMARY = f"""
- **{(d > 0).mean():.0%}** des locations sont rendues en retard, **{(d > 60).mean():.0%}** avec plus d'une heure ; retard médian : **{d.median():.0f} min**.
- **{len(pairs)}** locations suivent une autre à moins de 12 h ; **{N_PROBLEMS}** ({N_PROBLEMS / len(pairs):.1%}) ont subi une attente (médiane : {pb.wait.median():.0f} min).
- Taux d'annulation de la location suivante : **{canc[True]:.0f} %** après une attente, contre **{canc[False]:.0f} %** sinon.
"""


@spaces.GPU
def update(scope, threshold):
    b = blocked_for(threshold, scope)
    kpis = (f"| Locations bloquées | Locations affectées | Cas problématiques résolus | Bloquées sans problème |\n"
            f"|---|---|---|---|\n"
            f"| **{len(b)}** ({len(b) / N_TOTAL:.1%} des locations) | **{(b.state == 'ended').sum() / N_ENDED:.1%}** | "
            f"**{int(b.problem.sum())} / {N_PROBLEMS}** ({b.problem.sum() / N_PROBLEMS:.0%}) | **{int((~b.problem).sum())}** |")
    f1 = px.line(SIM, x="seuil", y="ca", color="périmètre", color_discrete_map=CMAP, title="Part des locations affectée (%)")
    f2 = px.line(SIM, x="seuil", y="résolus", color="périmètre", color_discrete_map=CMAP, title="Cas problématiques résolus (%)")
    f3 = px.line(SIM, x="ca", y="résolus", color="périmètre", color_discrete_map=CMAP,
                 title="Compromis : cas résolus vs Locations affectées", labels={"ca": "Locations affectées (%)", "résolus": "Cas résolus (%)"})
    f1.add_vline(x=threshold, line_dash="dot"); f2.add_vline(x=threshold, line_dash="dot")
    return kpis, f1, f2, f3


with gr.Blocks(title="GetAround — délais entre locations") as demo:
    gr.Markdown("# 🚗 GetAround — Quel délai minimum entre deux locations ?\n"
                "Le chiffre d'affaires est approximé par le nombre de locations (pas de prix dans ce fichier).")
    with gr.Row():
        scope = gr.Radio(list(SCOPES), value="Toutes", label="Périmètre")
        threshold = gr.Slider(0, 720, value=120, step=15, label="Délai minimum (minutes)")
    kpis = gr.Markdown()
    with gr.Tabs():
        with gr.Tab("Seuil & périmètre"):
            with gr.Row():
                p1, p2 = gr.Plot(), gr.Plot()
            p3 = gr.Plot()
        with gr.Tab("Retards & impact"):
            gr.Markdown(SUMMARY)
            with gr.Row():
                gr.Plot(FIG_DELAY); gr.Plot(FIG_WAIT)
    outs = [kpis, p1, p2, p3]
    for c in (scope, threshold):
        c.change(update, [scope, threshold], outs)
    demo.load(update, [scope, threshold], outs)

if __name__ == "__main__":
    demo.launch()
