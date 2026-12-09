import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from common import *

setup("Hazards", "🧫")
hero("Hazards and pathways", "Biological and chemical hazards: how they reach food and what they do")

table(HAZARDS); cite("R1", "R5", "R9"); download(HAZARDS, "hazard_groups")

labels = ["Biological hazards", "Chemical hazards", "Raw materials / animals", "Unsafe water", "Processing & handling",
          "Environmental pollution", "Most illnesses", "Deaths & DALYs"]
src = [0, 0, 0, 1, 1, 2, 3, 4, 5, 3, 5]; tgt = [2, 3, 4, 3, 5, 6, 6, 6, 7, 7, 7]
f = go.Figure(go.Sankey(node=dict(label=labels, pad=20, color=[DARK, ORANGE, GREY, GREY, GREY, GREY, TEAL, TEAL]),
                        link=dict(source=src, target=tgt, value=[1] * len(src))))
f.update_layout(title="From hazard to burden (conceptual flow, not quantitative)")
st.plotly_chart(fig(f, 460), use_container_width=True)

st.subheader("Key hazard facts")
a, b, c = st.columns(3)
with a: card("Norovirus (US)", "Causes the largest number of foodborne illnesses in the CDC estimates [R1].")
with b: card("Non-typhoidal Salmonella (US)", "A leading cause of foodborne mortality in the CDC estimates [R1].")
with c: card("Chemicals", "Lead can harm the developing nervous system; inorganic arsenic is linked to serious long-term health risks [R9].")

st.subheader("From pathway to control")
ctrl = pd.DataFrame({
 "Pathway": ["Contaminated raw materials / infected animals", "Unsafe water", "Inadequate processing or cooking", "Unhygienic preparation", "Poor temperature control", "Environmental pollution / contaminated soil or water"],
 "Control measure": ["Safe raw materials, risk-based inspection, traceability", "Safe water and sanitation", "Cook thoroughly; HACCP-based controls", "Keep clean; food-handler training; separate raw and cooked", "Keep food at safe temperatures; cold chain", "Environmental monitoring; safe agricultural inputs; contaminant control"],
 "Ref codes": ["R3,R7", "R7,R9", "R3,R7", "R7,R3", "R7", "R9"]})
table(ctrl); download(ctrl, "pathway_controls")
st.write("Illnesses, deaths and DALYs are examined separately because each measures a different dimension of burden [R9].")
