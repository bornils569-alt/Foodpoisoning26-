import json
import streamlit as st
from common import *

setup("Data Center", "🗂️")
hero("Data Center", "Filter, view and download every figure used on this site")
note("Values are exactly as reported by each source, within its own scope. Compare across sources with care.")

c1, c2, c3 = st.columns(3)
src = c1.multiselect("Source", sorted(INDICATORS.Source.unique()), default=sorted(INDICATORS.Source.unique()))
typ = c2.multiselect("Evidence type", sorted(INDICATORS["Evidence type"].unique()), default=sorted(INDICATORS["Evidence type"].unique()))
q = c3.text_input("Search indicator", "")
df = INDICATORS[INDICATORS.Source.isin(src) & INDICATORS["Evidence type"].isin(typ)]
if q: df = df[df.Indicator.str.contains(q, case=False, na=False)]
st.caption(f"{len(df)} of {len(INDICATORS)} records")
show = df.copy(); show["Value"] = show["Value"].map(lambda v: f"{v:,.1f}".rstrip("0").rstrip("."))
table(show); download(df, "food_poisoning_indicators")

st.subheader("Other datasets")
t1, t2 = st.tabs(["Hazard groups", "Vulnerable groups"])
with t1: table(HAZARDS); download(HAZARDS, "hazard_groups_data")
with t2: table(GROUPS); download(GROUPS, "vulnerable_groups_data")

st.subheader("Everything in one file")
bundle = {"indicators": INDICATORS.to_dict("records"), "hazards": HAZARDS.to_dict("records"),
          "vulnerable_groups": GROUPS.to_dict("records"), "references": REFS.to_dict("records")}
st.download_button("⬇ Download all data (JSON)", json.dumps(bundle, indent=2, ensure_ascii=False).encode("utf-8"), "food_poisoning_all_data.json", "application/json")
