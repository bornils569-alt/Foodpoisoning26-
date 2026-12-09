import streamlit as st
from common import *

setup("References", "📚")
hero("References and official resources", "Every reference code [R1]-[R14] on this site points to an entry below")

q = st.text_input("Search references (author, year, topic)", "")
df = REFS[REFS.apply(lambda r: q.lower() in " ".join(map(str, r.values)).lower(), axis=1)] if q else REFS
for _, r in df.iterrows():
    st.markdown(f"**[{r.Code}]** {r['Full reference (APA)']}  \n[{r.Link}]({r.Link})")
st.caption(f"{len(df)} of {len(REFS)} references shown")
download(REFS, "references")
st.download_button("⬇ Download as text (APA)", "\n\n".join(f"[{r.Code}] {r['Full reference (APA)']} {r.Link}" for _, r in REFS.iterrows()).encode("utf-8"), "references.txt", "text/plain")
note("Verify the full bibliographic record of the 2026 WHO report and the Lancet article [R9, R10] before formal submission.")

st.subheader("Official resources")
st.markdown("[WHO Food Safety](https://www.who.int/health-topics/food-safety) • [FAO Food Safety](https://www.fao.org/food-safety/) • "
            "[World Bank Open Knowledge Repository](https://openknowledge.worldbank.org/) • [CDC Food Safety](https://www.cdc.gov/food-safety/) • "
            "[EFSA](https://www.efsa.europa.eu/) • [ECDC](https://www.ecdc.europa.eu/)")
