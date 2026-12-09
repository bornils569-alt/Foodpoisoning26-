import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from common import *

setup("Economic Impact", "💰")
hero("Economic and social impact", "Costs of unsafe food go far beyond medical treatment")

st.metric("Cost in low- and middle-income economies (World Bank, 2019)", "about US$110 billion per year")
cite("R6")
f = go.Figure(go.Pie(labels=["Lost productivity and medical expenses (LMICs)"], values=[110], hole=.55, marker_colors=[TEAL], textinfo="label+value"))
f.update_layout(title="World Bank estimate (US$ billion per year)", showlegend=False)
st.plotly_chart(fig(f, 340), use_container_width=True)

st.subheader("Consequences")
cons = pd.DataFrame({
 "Consequence": ["Reduced workforce participation", "Disrupted household income", "Higher medical expenditure", "Damaged confidence in food businesses and trade", "Productivity losses (WHO)"],
 "Affects": ["Economy, employers", "Households", "Households, health systems", "Food businesses, trade", "Economy"],
 "Ref codes": ["R6,R9", "R6,R9", "R6", "R6,R9", "R9"]})
table(cons); download(cons, "economic_consequences")
note("World Bank (2019) and WHO (2026) estimates use different periods, populations and methods, so they are not compared as one continuous series.")
