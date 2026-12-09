import streamlit as st
from common import *

setup("Home", "🍽️")
hero("Food Poisoning: Global Burden, Hazards and Prevention",
     "A narrative literature review presented as an interactive website")
note("Use the menu on the left to open each page: Global Burden, Hazards, Vulnerable Groups, Economic Impact, Prevention Policy, Methodology, Data Center and References.")

c1, c2, c3, c4 = st.columns(4)
c1.metric("WHO illnesses (2021)", "866 million")
c2.metric("WHO deaths (2021)", "1.52 million")
c3.metric("DALYs lost (WHO)", "57.1 million")
c4.metric("Cost in LMICs (World Bank)", "US$110 billion/yr")
cite("R6", "R9")
st.caption("Figures come from different sources and scopes and should not be added together.")
