# Dubai Hills Estate Off-Plan Property Analysis

Exploratory analysis of off-plan property projects in Dubai Hills Estate, Dubai, using Python. The project looks at which projects are most expensive, which sell the most, and whether price is related to sales.

## Dataset
- **Source:** [Dubai Hills Estate Off-Plan Projects 2026 (Kaggle)](PASTE-YOUR-KAGGLE-LINK-HERE)
- **Size:** 30 projects, with sales counts, median, minimum and maximum prices, price per sq ft, bedroom types and latest sale month

## Tools
Python, pandas, matplotlib, seaborn, Jupyter/Kaggle Notebook

## What I did
1. Loaded and inspected the data
2. Cleaned it: converted price columns to numbers, converted sale months to dates, and extracted minimum and maximum bedroom counts from text such as "1, 2 and 3 BR"
3. Explored the data and built 4 visualisations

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

## Next steps
- Build a price prediction model using scikit-learn
- Create an interactive Streamlit app where users pick an area and size to see an estimated price

## Author
Fathimathul Hamna Shamsheer
