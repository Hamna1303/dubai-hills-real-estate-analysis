# Dubai Hills Estate Off-Plan Property Analysis

🔗 **Live app:** [Dubai Hills Estate Price Estimator](https://dubai-hills-price-estimator.streamlit.app)

Exploratory analysis of off-plan property projects in Dubai Hills Estate, Dubai, using Python. The project looks at which projects are most expensive, which sell the most, and whether price is related to sales.

## Dataset
- **Source:** https://www.kaggle.com/datasets/hamnashamsheer/dubai-hills-estate-offplan-projects-2026

- **Size:** 30 projects, with sales counts, median, minimum and maximum prices, price per sq ft, bedroom types and latest sale month

- **Original data:** Invest Dubai Off-Plan (CC BY 4.0)

## Tools
Python, pandas, matplotlib, seaborn, SQL (DuckDB), scikit-learn, Streamlit, Jupyter/Kaggle Notebook

## What I did
1. Loaded and inspected the data
2. Cleaned it: checked that price columns are numeric, converted sale months to dates, and extracted minimum and maximum bedroom counts from text such as "1, 2 and 3 BR"
3. Explored the data and built 4 visualisations
4. Queried the data with SQL (DuckDB)
5. Built a prediction model and app

## Key findings

### 1. Most expensive projects
Mallside Residence and Keturah Reserve are the priciest, at roughly AED 3,200 per sq ft.

![Top 10 by price per sq ft](images/top10_price_per_sqft.png)

### 2. Best-selling projects
Palace Residences Hillside A led with about 195 off-plan sales, followed by Greencrest with about 145. Every other project sold under 70.

![Top 10 by off-plan sales](images/top10_offplan_sales.png)

### 3. Price vs sales
Projects priced above AED 3,000 per sq ft recorded very few sales. Most sales happened between AED 2,100 and 2,700 per sq ft.

![Price vs sales](images/price_vs_sales.png)

### 4. Price range of the best sellers
Price ranges for the 10 best-selling projects, from the cheapest to the most expensive unit, with the median marked.

![Price range of top sellers](images/price_range_top_sellers.png)

## Limitations
The data covers only 30 off-plan projects in one community, so these are patterns I observed and not proof for the whole Dubai market.

## Price prediction model and app

I built a simple linear regression model (scikit-learn) that estimates a project's median sale price from three inputs: median price per sq ft, minimum bedrooms and maximum bedrooms. I deployed it as an interactive app using Streamlit.

**Result on a small test set (6 projects):**
- R2 score: 0.78
- Average error: about AED 655,000
- It is close on some mid-priced projects but off by up to about AED 700,000 on others, but underestimates the most expensive one (actual AED 7.67M, predicted about AED 5.5M), because the training data has very few high-priced examples.

![Actual vs predicted prices](images/actual_vs_predicted.png)

**Files:** `app.py` (the Streamlit app), `model.json` (the trained model's coefficients), `requirements.txt`

## Author
Fathimathul Hamna Shamsheer
