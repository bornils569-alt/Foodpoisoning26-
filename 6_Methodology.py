import streamlit as st
import pandas as pd
from common import *

setup("Methodology", "🔬")
hero("Methodology, limitations and future work", "Structured-search narrative literature review using secondary data only")
note("This is a narrative review, not a registered systematic review. It does not follow PRISMA 2020 [R14] and makes no claim of exhaustive coverage or statistical pooling.")

st.subheader("Workflow")
steps = [("1 Define", "Research questions and objectives"), ("2 Identify", "Google Scholar, PubMed, ScienceDirect; WHO, FAO, World Bank, CDC, EFSA, ECDC, Codex"),
         ("3 Search", "Search concepts combined with AND / OR"), ("4 Screen", "Titles, abstracts, full texts; English; mainly 2010-2026"),
         ("5 Extract", "Year, scope, hazard, illnesses, deaths, DALYs, outbreaks, costs, prevention"), ("6 Synthesise", "Descriptive comparison and thematic synthesis")]
for row in (steps[:3], steps[3:]):
    for col, (h, t) in zip(st.columns(3), row):
        with col: card(h, t)
    st.write("")

t1, t2, t3, t4 = st.tabs(["Design & sampling", "Tools & analysis", "Ethics", "Limitations & future work"])
with t1:
    st.write("**Design:** narrative review of peer-reviewed research and institutional publications [R11, R12]. No experiments, surveys or interviews.")
    st.write("**Population and sample:** published research and reports on foodborne hazards, burden, consequences and prevention. Sources were chosen purposively for relevance, "
             "institutional credibility, methodological transparency and contribution. Judged by quality, not number of sources.")
with t2:
    st.write("**Search concepts:**")
    st.code('"foodborne disease"  "food poisoning"  "foodborne pathogens"  "chemical food contamination"  "global disease burden"\n'
            '"DALYs"  "economic impact of unsafe food"  "foodborne surveillance"  "HACCP"  "food safety governance"')
    st.write("**Data-extraction form fields:** publication year, geographical scope, hazard category, affected population, illnesses, deaths, DALYs, outbreak counts, hospitalizations, economic estimates, prevention measures.")
    st.write("**Quality guide:** SANRA checklist, used as a checklist and not a score [R12]. **Analysis:** thematic synthesis [R13] by hazard type, geography, population group, health outcome and prevention approach.")
with t3:
    st.write("Only published, public secondary data were used. No human participants and no personal data, so consent and anonymity do not arise. All sources are cited, "
             "figures keep their original scope, and modelled estimates are identified as such.")
with t4:
    a, b = st.columns(2)
    a.markdown("**Limitations**\n- Underreporting where diagnosis and surveillance are limited\n- Different case definitions across countries\n- Global estimates depend on data, assumptions and modelling\n- Selected databases and English focus may miss publications\n- No primary data or meta-analysis; causal effectiveness cannot be established")
    b.markdown("**Future research priorities**\n- Strengthen outbreak reporting, laboratory diagnosis and surveillance\n- Study street food, drinking water, fresh produce, cold chain\n- Expand monitoring of arsenic, lead and other chemicals\n- Evaluate food-handler training with observed practices and health outcomes\n- Study climate change, environment and antimicrobial resistance")
