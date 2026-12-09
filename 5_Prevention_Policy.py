import streamlit as st
import pandas as pd
from common import *

setup("Prevention and Policy", "🛡️")
hero("Prevention, surveillance and policy", "Layered protection across the whole food chain")

st.subheader("WHO Five Keys to Safer Food [R7]")
keys = {"1. Keep clean": "Clean hands, surfaces and equipment.", "2. Separate raw and cooked": "Prevent cross-contamination between raw and cooked foods.",
        "3. Cook thoroughly": "Cook food to safe temperatures.", "4. Keep food at safe temperatures": "Control temperature in storage and serving.",
        "5. Use safe water and raw materials": "Begin with safe inputs."}
cols = st.columns(5)
for col, (k, v) in zip(cols, keys.items()):
    with col: card(k, v)

st.subheader("Layered responsibility")
lay = pd.DataFrame({"Actor": ["Households & food handlers", "Food businesses", "Governments", "International institutions"],
 "Key actions": ["Practical hygiene and temperature-control guidance", "HACCP-based preventive systems, traceability, staff training",
                 "Risk-based inspection, laboratory capacity, outbreak coordination, chemical-contaminant monitoring", "Common standards, technical assistance, comparable reporting"],
 "Ref codes": ["R7", "R3", "R8", "R4,R8"]})
table(lay); download(lay, "layered_responsibility")

st.subheader("Frameworks and guidance")
fw = pd.DataFrame({"Framework": ["Codex General Principles of Food Hygiene (2022)", "HACCP", "WHO Global Strategy for Food Safety 2022-2030", "FAO One Health approach", "WHO Five Keys to Safer Food"],
 "Role": ["Internationally recognised hygiene guidance", "Preventive control system built on hazard analysis", "Stronger national food-control systems, risk assessment, cooperation",
          "Links human, animal, plant and environmental health", "Simple behaviour guidance for safer food"],
 "Ref codes": ["R3", "R3", "R8", "R4", "R7"]})
table(fw); download(fw, "frameworks")

st.subheader("Surveillance example")
st.metric("Foodborne outbreaks, EU reporting area, 2024", "6,558")
cite("R2")
st.caption("A regional figure; it cannot be generalized to the world.")
note("Effectiveness depends on implementation, infrastructure, enforcement and public compliance. The sources do not establish that any single intervention caused a fall in disease.")

st.subheader("Conclusion")
st.write("Food safety cannot be secured by consumer behaviour alone. Safe water, hygienic production, proper cooking and storage, chemical-risk management, "
         "laboratory surveillance, effective regulation and international cooperation must work together.")
st.success("Safe food is a commitment to protecting human health, strengthening societies and securing a healthier future.")
