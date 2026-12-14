import json

import streamlit as st

st.set_page_config(page_title="Dubai Hills Estate Price Estimator", page_icon="🏙️")

# Load the coefficients saved from the notebook's linear regression model
with open("model.json") as f:
    params = json.load(f)

BED_LABELS = {0: "Studio", 1: "1 BR", 2: "2 BR", 3: "3 BR", 4: "4 BR"}

st.title("🏙️ Dubai Hills Estate Price Estimator")
st.write(
    "Estimate the median sale price of an off-plan project in Dubai Hills Estate "
    "from its price per sq ft and the unit types it sells."
)

price_sqft = st.slider(
    "Median price per sq ft (AED)", min_value=1800, max_value=3400, value=2500, step=50
)
min_bed = st.selectbox(
    "Smallest unit type", options=list(BED_LABELS), format_func=lambda k: BED_LABELS[k], index=1
)
max_bed = st.selectbox(
    "Largest unit type", options=list(BED_LABELS), format_func=lambda k: BED_LABELS[k], index=3
)

if max_bed < min_bed:
    st.error("The largest unit type can't be smaller than the smallest one.")
else:
    values = {
        "median_aed_per_sqft": price_sqft,
        "min_bedrooms": min_bed,
        "max_bedrooms": max_bed,
    }
    estimate = params["intercept"] + sum(
        coef * values[name] for name, coef in zip(params["features"], params["coef"])
    )
    estimate = max(estimate, 0)
    st.metric("Estimated median sale price", f"AED {estimate:,.0f}")

st.caption(
    "About this model: a simple linear regression trained on only 30 off-plan projects "
    "in Dubai Hills Estate. On a small test set it reached an R2 of 0.78 with an average "
    "error of about AED 655,000, and it struggles with the most expensive projects. "
    "This is a learning project, not a property valuation tool."
)
