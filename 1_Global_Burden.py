import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from common import *

setup("Global Burden", "🌍")
hero("Global burden of foodborne disease", "Illnesses, hospitalizations, deaths and DALYs across four institutional sources")
note("WHO, CDC, EFSA-ECDC and the World Bank differ in period, population and method. Show them side by side; do not add them together or read them as one time series.")

st.subheader("Indicators by reporting source")
NR = "Not reported"
table(pd.DataFrame({
 "Indicator": ["Illnesses", "Deaths", "DALYs lost", "Hospitalizations", "Foodborne outbreaks", "Economic cost"],
 "WHO global (2021)": ["866 million", "1.52 million", "57.1 million", NR, NR, NR],
 "CDC United States": ["48 million/yr", "3,000/yr", NR, "128,000/yr", NR, NR],
 "EFSA-ECDC EU (2024)": [NR, NR, NR, NR, "6,558", NR],
 "World Bank LMICs (2019)": [NR, NR, NR, NR, NR, "US$110 billion/yr"]}))
cite("R1", "R2", "R6", "R9")

cats = ["Illnesses", "Hospitalizations", "Deaths"]
who = [val("WHO", "Illnesses"), None, val("WHO", "Deaths")]
cdc = [val("CDC", "Illnesses"), val("CDC", "Hospitalizations"), val("CDC", "Deaths")]
t1, t2, t3, t4, t5 = st.tabs(["Bar chart", "Severity line", "Scatter", "Within-source ratios", "2010 vs 2021"])

with t1:
    f = go.Figure([go.Bar(name="WHO global (2021)", x=cats, y=who, marker_color=DARK, text=["866 million", "not reported", "1.52 million"], textposition="outside"),
                   go.Bar(name="CDC United States (per year)", x=cats, y=cdc, marker_color=TEAL, text=["48 million", "128,000", "3,000"], textposition="outside")])
    f.update_layout(barmode="group", yaxis_type="log", yaxis_title="Cases (log scale)", title="Illnesses, hospitalizations and deaths by source")
    st.plotly_chart(fig(f), use_container_width=True)
    st.caption("Log scale is used because values range from 3,000 to 866 million. WHO did not report hospitalizations.")
with t2:
    f = go.Figure([go.Scatter(x=cats, y=cdc, mode="lines+markers+text", name="CDC United States", line=dict(color=TEAL, width=3), text=["48M", "128K", "3K"], textposition="top right"),
                   go.Scatter(x=["Illnesses", "Deaths"], y=[866e6, 1.52e6], mode="lines+markers+text", name="WHO global (hospitalizations not reported)",
                              line=dict(color=DARK, dash="dash", width=3), text=["866M", "1.52M"], textposition="top right")])
    f.update_layout(yaxis_type="log", yaxis_title="Cases (log scale)", title="Fall in numbers from illness to death")
    st.plotly_chart(fig(f), use_container_width=True)
    st.caption("The two lines describe different populations and are not directly comparable.")
with t3:
    f = go.Figure(go.Scatter(x=[866e6, 48e6], y=[1.52e6, 3000], mode="markers+text", text=["WHO global (2021)", "CDC US (per year)"],
                             textposition="top center", marker=dict(size=18, color=[DARK, TEAL])))
    f.update_layout(xaxis_type="log", yaxis_type="log", xaxis_title="Illnesses (log scale)", yaxis_title="Deaths (log scale)", title="Illnesses vs deaths", showlegend=False)
    st.plotly_chart(fig(f), use_container_width=True)
    st.caption("Only two estimates report both indicators, so the plot shows position only and no trend is inferred.")
with t4:
    st.write("Ratios are calculated **inside each source only**. They must not be used to compare WHO with CDC.")
    r = pd.DataFrame({"Ratio (within source)": ["WHO: deaths per 1,000 illnesses", "WHO: DALYs per death", "CDC: hospitalizations per 100 illnesses", "CDC: deaths per 100,000 illnesses"],
                      "Value": [round(1.52e6 / 866e6 * 1000, 2), round(57.1e6 / 1.52e6, 1), round(128000 / 48e6 * 100, 2), round(3000 / 48e6 * 1e5, 2)],
                      "Calculated from": ["R9 (1.52M / 866M)", "R9 (57.1M / 1.52M)", "R1 (128,000 / 48M)", "R1 (3,000 / 48M)"]})
    table(r); download(r, "within_source_ratios")
with t5:
    note("The 2010 and 2021 estimates cover different hazard lists (31 vs 42) and methods. Do not read them as a continuous trend.")
    m = [("Hazards covered", 31, 42), ("Illnesses (million)", 600, 866), ("Deaths (thousand)", 420, 1520), ("DALYs (million)", 33, 57.1)]
    cols = st.columns(4)
    for col, (n, a, b) in zip(cols, m):
        f = go.Figure(go.Bar(x=["2010", "2021"], y=[a, b], marker_color=[GREY, DARK], text=[a, b], textposition="outside"))
        f.update_layout(title=n, showlegend=False, yaxis_range=[0, max(a, b) * 1.25])
        col.plotly_chart(fig(f, 300), use_container_width=True)
    cite("R5", "R9")

st.subheader("Download")
download(INDICATORS[INDICATORS.Source.isin(["WHO", "CDC", "EFSA-ECDC", "World Bank"])], "indicators_by_source")
