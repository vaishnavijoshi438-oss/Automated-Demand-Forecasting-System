# DemandIQ — Automated Demand Forecasting & Inventory Intelligence

An end-to-end retail demand forecasting system that transforms daily sales history into short-term demand forecasts and inventory replenishment recommendations.

**Stack:** Python · Pandas · NumPy · Scikit-learn · Streamlit · Plotly · Joblib

## Live capabilities
- Executive overview with historical demand, sales value and forecast KPIs
- Store and category filters
- Product-level demand exploration
- 30-day recursive demand forecasts
- Inventory replenishment recommendations using lead-time and safety-stock assumptions
- Model validation with MAE, RMSE and WAPE
- Downloadable forecast and reorder-plan CSV files

## Important dataset note
The included dataset is **synthetic demo data** generated for this portfolio project. It represents multiple retail stores, products, promotions, prices, calendar effects and demand patterns. It is not real retailer data and should not be presented as actual market evidence.

## Project structure
```text
Automated-Demand-Forecasting-System/
├── app.py
├── requirements.txt
├── data/
│   └── daily_demand.csv
├── models/
├── reports/
└── src/
    ├── generate_data.py
    ├── forecasting.py
    └── make_forecast.py
```

## Run locally (Windows PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python src/forecasting.py
python src/make_forecast.py
streamlit run app.py
```

If you want to regenerate the sample dataset:
```powershell
python src/generate_data.py
```
Then rerun the training and forecast commands.

## Methodology
1. Daily sales history is sorted independently by store and SKU.
2. Calendar, promotion, price, lag and rolling-window features are created.
3. A chronological holdout split is used to reduce time leakage.
4. A HistGradientBoostingRegressor is trained on the earlier period.
5. Performance is reported using MAE, RMSE and WAPE.
6. A recursive 30-day forecast is generated for each store-SKU pair.
7. Suggested replenishment is calculated using a 7-day lead-time assumption plus a 20% safety-stock buffer.

## Business interpretation
The forecast can support replenishment planning, demand visibility and product prioritization. Actual inventory decisions should also account for on-hand stock, supplier lead-time variability, minimum order quantities, stockout history and business constraints.

## Author
**Vaishnavi Joshi**  
B.Sc. Data Science | Aspiring Data Analyst  
GitHub: https://github.com/vaishnavijoshi438-oss  
LinkedIn: https://www.linkedin.com/in/vaishnavi-j1

## Disclaimer
This is a portfolio demonstration. Forecasts and replenishment quantities are estimates from synthetic data and illustrative assumptions, not guaranteed business outcomes.
