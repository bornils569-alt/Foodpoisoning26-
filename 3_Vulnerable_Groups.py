import streamlit as st
import plotly.graph_objects as go
from common import *

setup("Vulnerable Groups", "👶")
hero("Regions and vulnerable groups", "Who carries the greatest burden, and why")

u5d, u5p = val("Havelaar et al.", "Under-5 share of DALY burden"), val("Havelaar et al.", "Under-5 share of world population")
f = go.Figure(go.Bar(x=["Share of world population", "Share of foodborne DALY burden"], y=[u5p, u5d], marker_color=[GREY, ORANGE],
                     text=[f"about {u5p:g}%", f"{u5d:g}%"], textposition="outside"))
f.update_layout(yaxis_title="Percent", yaxis_range=[0, 50], title="Children under 5: population share vs DALY share (2010 estimates)", showlegend=False)
st.plotly_chart(fig(f), use_container_width=True)
st.metric("Burden multiplier (calculated)", f"about {u5d / u5p:.1f}x", help="40% divided by about 9%. Calculated from R5 figures.")
cite("R5")

st.subheader("Groups and regions at higher risk")
table(GROUPS); download(GROUPS, "vulnerable_groups"); cite("R5", "R9")

st.subheader("What compounds the risk")
a, b = st.columns(2)
a.markdown("- Safe-water access\n- Sanitation\n- Food inspection")
b.markdown("- Laboratory capacity\n- Healthcare access\n- Underreporting where surveillance is weak")
st.write("The sources support targeted investment in child health, safe water and sanitation, food-safety monitoring and public education in high-burden settings [R9].")
note("The paper reports regional findings as comparisons, so no regional totals are shown.")
