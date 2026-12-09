import streamlit as st
import pandas as pd

DARK, TEAL, ORANGE, GREY = "#1f2d3d", "#1a9e8f", "#e8833a", "#9aa5b1"


def setup(title, icon="🍽️"):
    st.set_page_config(page_title=f"{title} | Food Poisoning", page_icon=icon, layout="wide")


def hero(title, subtitle=""):
    st.title(title)
    if subtitle:
        st.caption(subtitle)


def note(text):
    st.info(text)


def card(title, text):
    st.markdown(
        f"<div style='border:1px solid #d0d7de;border-radius:10px;padding:12px;height:100%'>"
        f"<b>{title}</b><br><span style='font-size:0.9em'>{text}</span></div>",
        unsafe_allow_html=True,
    )


def cite(*codes):
    st.caption("Sources: " + ", ".join(f"[{c}]" for c in codes))


def table(df):
    st.dataframe(df, hide_index=True, use_container_width=True)


def download(df, name):
    st.download_button("⬇ Download CSV", df.to_csv(index=False).encode("utf-8"), f"{name}.csv", "text/csv", key=f"dl_{name}")


def fig(f, height=420):
    f.update_layout(height=height, template="plotly_white", margin=dict(l=20, r=20, t=60, b=20))
    return f


def val(source, indicator):
    r = INDICATORS[(INDICATORS.Source == source) & (INDICATORS.Indicator == indicator)]
    return float(r.Value.iloc[0])


# ---- DATA: rebuilt from the numbers that appear on the pages. Check every row against your paper. ----
_rep, _mod = "Reported estimate", "Modelled estimate"
INDICATORS = pd.DataFrame([
    ("WHO", "Illnesses", 866e6, _mod, "R9"),
    ("WHO", "Deaths", 1.52e6, _mod, "R9"),
    ("WHO", "DALYs", 57.1e6, _mod, "R9"),
    ("CDC", "Illnesses", 48e6, _mod, "R1"),
    ("CDC", "Hospitalizations", 128000, _mod, "R1"),
    ("CDC", "Deaths", 3000, _mod, "R1"),
    ("EFSA-ECDC", "Foodborne outbreaks", 6558, _rep, "R2"),
    ("World Bank", "Economic cost (US$ per year)", 110e9, _mod, "R6"),
    ("Havelaar et al.", "Under-5 share of DALY burden", 40, _mod, "R5"),
    ("Havelaar et al.", "Under-5 share of world population", 9, _mod, "R5"),
], columns=["Source", "Indicator", "Value", "Evidence type", "Ref codes"])

HAZARDS = pd.DataFrame({
    "Hazard group": ["Biological hazards", "Chemical hazards"],
    "Examples": ["Norovirus, non-typhoidal Salmonella (add others from your paper)", "Lead, inorganic arsenic (add others from your paper)"],
    "Ref codes": ["R1,R5,R9", "R9"],
})

GROUPS = pd.DataFrame({
    "Group / region": ["Children under 5", "Low- and middle-income settings"],
    "Why at higher risk": ["Carry about 40% of foodborne DALY burden with about 9% of world population (2010 estimates)",
                           "Weaker water, sanitation, inspection and surveillance (add details from your paper)"],
    "Ref codes": ["R5", "R5,R9"],
})

_todo = "TO VERIFY - replace with your exact reference"
REFS = pd.DataFrame([
    ("R1", "Scallan, E., et al. (2011). Foodborne illness acquired in the United States - major pathogens. Emerging Infectious Diseases, 17(1), 7-15.", "https://wwwnc.cdc.gov/eid/article/17/1/p1-1101_article"),
    ("R2", "EFSA & ECDC. One Health zoonoses report (2024 data). " + _todo, "https://www.efsa.europa.eu/"),
    ("R3", "Codex Alimentarius Commission. General Principles of Food Hygiene (CXC 1-1969, 2022).", "https://www.fao.org/fao-who-codexalimentarius/"),
    ("R4", "FAO. One Health approach. " + _todo, "https://www.fao.org/one-health/"),
    ("R5", "Havelaar, A. H., et al. (2015). World Health Organization global estimates and regional comparisons of the burden of foodborne disease in 2010. PLoS Medicine, 12(12), e1001923.", "https://doi.org/10.1371/journal.pmed.1001923"),
    ("R6", "Jaffee, S., et al. (2019). The Safe Food Imperative. World Bank.", "https://openknowledge.worldbank.org/"),
    ("R7", "WHO. Five Keys to Safer Food. " + _todo, "https://www.who.int/health-topics/food-safety"),
    ("R8", "WHO. Global Strategy for Food Safety 2022-2030.", "https://www.who.int/health-topics/food-safety"),
    ("R9", "WHO (2026). Global estimates of foodborne disease burden. " + _todo, "https://www.who.int/health-topics/food-safety"),
    ("R10", "Lancet article. " + _todo, "https://www.thelancet.com/"),
    ("R11", "Narrative review methodology reference. " + _todo, "https://scholar.google.com/"),
    ("R12", "Baethge, C., et al. (2019). SANRA - a scale for the quality assessment of narrative review articles. Research Integrity and Peer Review, 4, 5.", "https://doi.org/10.1186/s41073-019-0064-8"),
    ("R13", "Thomas, J., & Harden, A. (2008). Methods for the thematic synthesis of qualitative research in systematic reviews. BMC Medical Research Methodology, 8, 45.", "https://doi.org/10.1186/1471-2288-8-45"),
    ("R14", "Page, M. J., et al. (2021). The PRISMA 2020 statement. BMJ, 372, n71.", "https://doi.org/10.1136/bmj.n71"),
], columns=["Code", "Full reference (APA)", "Link"])
