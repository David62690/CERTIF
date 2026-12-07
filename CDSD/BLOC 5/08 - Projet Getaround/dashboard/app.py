from pathlib import Path
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="Projet Bloc 5 - GetAround - Délais entre locations", page_icon="🚗", layout="wide")
NIGHT, TEAL, ORANGE = "#0F2A3F", "#1F8A8A", "#F28C28"
DATA = Path(__file__).parent / "data" / "get_around_delay_analysis.xlsx"


@st.cache_data
def load():
    r = pd.read_excel(DATA, sheet_name="rentals_data")
    prev = r[["rental_id", "delay_at_checkout_in_minutes"]].rename(
        columns={"rental_id": "previous_ended_rental_id", "delay_at_checkout_in_minutes": "previous_delay"})
    p = r.merge(prev, on="previous_ended_rental_id", how="inner")
    p["delta"] = p.time_delta_with_previous_rental_in_minutes
    p["wait"] = p.previous_delay - p.delta
    p["problem"] = p.wait > 0
    return r, p


rentals, pairs = load()
n_total = len(rentals)
n_ended = int((rentals.state == "ended").sum())
n_problems = int(pairs.problem.sum())

st.title("GetAround — Quel délai minimum entre deux locations ?")
st.caption("Analyse des retards au check-out. Le chiffre d'affaires est exprimé par le nombre de locations.")

with st.sidebar:
    st.header("Paramètrage")
    scope = st.radio("Périmètre", ["Toutes", "Connect uniquement", "Mobile uniquement"])
    threshold = st.slider("Délai minimum (minutes)", 0, 720, 120, step=15)
    st.markdown("Les locations dont le délai avec la précédente est **inférieur** au seuil ne seraient plus proposées.")

scope_map = {"Toutes": None, "Connect uniquement": "connect", "Mobile uniquement": "mobile"}


def blocked_for(T, sc):
    s = pairs if scope_map[sc] is None else pairs[pairs.checkin_type == scope_map[sc]]
    return s[s.delta < T]


b = blocked_for(threshold, scope)
c1, c2, c3, c4 = st.columns(4)
c1.metric("Locations bloquées", f"{len(b):,}", f"{len(b) / n_total:.1%} des locations")
c2.metric("Locations affectées", f"{(b.state == 'ended').sum() / n_ended:.1%}")
c3.metric("Cas problématiques résolus", f"{int(b.problem.sum())} / {n_problems}", f"{b.problem.sum() / n_problems:.0%}")
c4.metric("Bloquées sans problème", f"{int((~b.problem).sum())}", help="Locations bloquées alors que le précédent n'était pas en retard")

tab1, tab2, tab3 = st.tabs(["Seuil & périmètre", "Retards au check-out", "Impact sur le conducteur suivant"])

with tab1:
    grid = list(range(0, 721, 15))
    rows = []
    for sc in scope_map:
        for T in grid:
            bb = blocked_for(T, sc)
            rows.append(dict(périmètre=sc, seuil=T, ca=(bb.state == "ended").sum() / n_ended * 100,
                             résolus=bb.problem.sum() / n_problems * 100))
    sim = pd.DataFrame(rows)
    cmap = {"Toutes": NIGHT, "Connect uniquement": TEAL, "Mobile uniquement": ORANGE}
    left, right = st.columns(2)
    f1 = px.line(sim, x="seuil", y="ca", color="périmètre", color_discrete_map=cmap, title="Part des locations affectée (%)")
    f1.add_vline(x=threshold, line_dash="dot")
    left.plotly_chart(f1, width="stretch")
    f2 = px.line(sim, x="seuil", y="résolus", color="périmètre", color_discrete_map=cmap, title="Cas problématiques résolus (%)")
    f2.add_vline(x=threshold, line_dash="dot")
    right.plotly_chart(f2, width="stretch")
    f3 = px.line(sim, x="ca", y="résolus", color="périmètre", color_discrete_map=cmap,
                 title="Compromis : cas résolus / Locations affectées", labels={"ca": "Locations affectées (%)", "résolus": "Cas résolus (%)"})
    st.plotly_chart(f3, width="stretch")

with tab2:
    ended = rentals[(rentals.state == "ended") & rentals.delay_at_checkout_in_minutes.notna()]
    d = ended.delay_at_checkout_in_minutes
    k1, k2, k3 = st.columns(3)
    k1.metric("Rendues en retard", f"{(d > 0).mean():.0%}")
    k2.metric("Retard > 60 min", f"{(d > 60).mean():.0%}")
    k3.metric("Retard médian", f"{d.median():.0f} min")
    fig = px.histogram(ended.assign(delay=d.clip(-300, 300)), x="delay", color="checkin_type", barmode="overlay", nbins=60,
                       color_discrete_map={"mobile": ORANGE, "connect": TEAL}, opacity=.7,
                       title="Retard au check-out (min, tronqué à ±300)")
    st.plotly_chart(fig, width="stretch")
    st.dataframe(ended.groupby("checkin_type").delay_at_checkout_in_minutes.describe().round(1))

with tab3:
    st.write(f"**{len(pairs)}** locations suivent une autre à moins de 12 h ; **{n_problems}** ({n_problems / len(pairs):.1%}) ont subi une attente.")
    pb = pairs[pairs.problem]
    fig = px.histogram(pb.assign(wait=pb.wait.clip(upper=240)), x="wait", nbins=40, color_discrete_sequence=[ORANGE],
                       title="Attente du conducteur suivant (min, tronqué à 240)")
    st.plotly_chart(fig, width="stretch")
    canc = pairs.groupby("problem").state.apply(lambda s: (s == "canceled").mean()).rename({False: "sans retard", True: "avec retard"})
    st.write("**Taux d'annulation de la location suivante**")
    st.bar_chart(canc * 100)
