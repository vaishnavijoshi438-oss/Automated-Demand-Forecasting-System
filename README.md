
# 📊 DemandIQ – Automated Demand Forecasting & Inventory Optimization System

<p align="center">
  <b>An End-to-End Machine Learning Application for Retail Demand Forecasting and Inventory Planning</b>
</p>

<p align="center">
  <a href="https://automated-demand-forecasting-system-uyji2kvcsxryvsch3qmokd.streamlit.app/">
    🚀 Live Demo
  </a>
  |
  <a href="https://github.com/vaishnavijoshi438-oss/Automated-Demand-Forecasting-System">
    💻 GitHub Repository
  </a>
</p>

---

## 🚀 Project Overview

DemandIQ is an end-to-end Automated Demand Forecasting and Inventory Optimization System designed to help retail businesses understand future product demand, analyze sales patterns, and make data-driven inventory planning decisions.

The application uses historical retail demand data and machine learning techniques to generate 30-day demand forecasts for multiple stores and products.

It provides an interactive Streamlit dashboard with demand analytics, product-level forecasting, inventory replenishment planning, and model evaluation.

**Business Objective:**  
Reduce inventory planning uncertainty, improve demand visibility, and support smarter replenishment decisions using predictive analytics.

> Note: This project uses synthetic retail demonstration data. Forecasts and business outputs are illustrative and should not be interpreted as actual market predictions.

---

## 🌐 Live Application

**Explore the deployed application:**

🔗 https://automated-demand-forecasting-system-uyji2kvcsxryvsch3qmokd.streamlit.app/

The live application provides:

- Executive demand overview
- Store and category analysis
- Product-level demand exploration
- 30-day demand forecasting
- Inventory replenishment planning
- Machine learning performance evaluation
- Downloadable CSV reports

---

## 🎯 Key Features

### 1. Executive Overview
- Total forecast demand KPIs
- Average daily demand
- Number of products and stores tracked
- Peak demand date
- Demand trends and category analysis
- Store-wise demand comparison
- Top products by forecast demand

### 2. Demand Explorer
- Product-level demand analysis
- Interactive demand trend charts
- SKU and product filtering
- Detailed forecast records

### 3. Forecast Planner
- 30-day future demand predictions
- Interactive date-range selection
- Store and category filters
- Forecast data visualization
- CSV export functionality

### 4. Inventory Optimizer
- Average daily demand calculation
- Lead-time-based replenishment planning
- Safety stock calculation
- Recommended stock quantity
- Suggested replenishment quantity
- Downloadable inventory plan

Planning assumptions:
- Supplier lead time: 7 days by default
- Safety stock buffer: 20% by default

These assumptions can be adjusted in the dashboard.

### 5. Model Performance
- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- Weighted Absolute Percentage Error (WAPE)
- Training and testing dataset statistics
- Test prediction records

---

## 🧠 Machine Learning Methodology

The project follows a chronological time-series forecasting workflow.

### Data Preparation
- Date parsing and preprocessing
- Missing-value handling
- Store and product-level demand organization
- Categorical feature encoding

### Feature Engineering

The forecasting pipeline uses:

- Lag features: 1, 7, 14 and 28 days
- Rolling mean features
- Rolling standard deviation
- Day of week
- Month and calendar features
- Weekend and holiday indicators
- Store and SKU information
- Category information
- Price and promotional indicators

### Model Training

**Algorithm:** HistGradientBoostingRegressor

The model is trained using a chronological train-test split to preserve the time-series order and reduce future-data leakage.

### Forecast Generation

The trained model generates recursive 30-day demand forecasts for each store-product combination.

---

## 📈 Model Evaluation

The current model evaluation results:

| Metric | Result |
|---|---:|
| MAE | 0.971 |
| RMSE | 1.294 |
| WAPE | 61.33% |
| Training Rows | 18,016 |
| Testing Rows | 4,480 |
| Training Cutoff | 2025-08-13 |

**Interpretation:**

- MAE measures average absolute prediction error.
- RMSE gives greater weight to larger prediction errors.
- WAPE measures total absolute error relative to actual demand.

The current WAPE indicates that forecast accuracy has room for improvement. Model performance should be compared with suitable business baselines before production use.

---

## 🏗️ Project Architecture

```text
Automated-Demand-Forecasting-System/
│
├── app.py
│
├── data/
│   ├── daily_demand.csv
│   └── DATA_DICTIONARY.md
│
├── src/
│   ├── generate_data.py
│   ├── forecasting.py
│   └── make_forecast.py
│
├── models/
│   └── demand_model.joblib
│
├── reports/
│   ├── model_metrics.json
│   ├── test_predictions.csv
│   └── future_forecast.csv
│
├── .streamlit/
│   └── config.toml
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Forecasting Model | HistGradientBoostingRegressor |
| Visualization | Plotly |
| Dashboard | Streamlit |
| Model Storage | Joblib |
| Data Format | CSV, JSON |
| Version Control | Git, GitHub |
| Deployment | Streamlit Community Cloud |

---

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/vaishnavijoshi438-oss/Automated-Demand-Forecasting-System.git
```

### 2. Navigate to Project Directory

```bash
cd Automated-Demand-Forecasting-System
```

### 3. Create Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate Virtual Environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Train the Forecasting Model

```bash
python src/forecasting.py
```

### 7. Generate Future Forecasts

```bash
python src/make_forecast.py
```

### 8. Launch Streamlit Application

```bash
streamlit run app.py
```

The application will open in your browser.

---

## 📦 Requirements

Main dependencies:

```text
pandas
numpy
scikit-learn
streamlit
plotly
joblib
```

Install all dependencies using:

```bash
pip install -r requirements.txt
```

---

## 📊 Business Applications

DemandIQ demonstrates how predictive analytics can support retail business operations.

Potential business applications include:

- Retail demand planning
- Store-level inventory management
- Product replenishment planning
- Stock requirement estimation
- Demand trend analysis
- Category-level demand monitoring
- Data-driven inventory decisions

The inventory recommendations are planning estimates, not confirmed purchase orders or supplier-specific recommendations.

---

## 🔮 Future Enhancements

- Compare multiple forecasting algorithms
- Hyperparameter optimization
- Advanced time-series forecasting models
- SHAP-based model explainability
- Real-time inventory integration
- Automated model retraining
- Interactive what-if demand scenarios
- Integration with real retail datasets

---

## 👩‍💻 Author

**Vaishnavi Joshi**

B.Sc. Data Science | Aspiring Data Analyst

**Technical Interests:**
- Data Analytics
- Machine Learning
- Business Intelligence
- Predictive Analytics
- Data Visualization

**Connect with me:**

- GitHub: https://github.com/vaishnavijoshi438-oss
- LinkedIn: https://www.linkedin.com/in/vaishnavi-j1

---

## ⭐ Support

If you find this project useful or interesting, consider giving the repository a star ⭐.

---

<p align="center">
  <b>DemandIQ – Transforming Historical Data into Actionable Demand Insights.</b>
</p>
