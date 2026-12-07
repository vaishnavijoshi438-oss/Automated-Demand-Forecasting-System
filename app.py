
from pathlib import Path
import json

import pandas as pd
import plotly.express as px
import streamlit as st


# -------------------- CONFIG --------------------

BASE_DIR = Path(__file__).resolve().parent
FORECAST_FILE = BASE_DIR / "reports" / "future_forecast.csv"
PREDICTIONS_FILE = BASE_DIR / "reports" / "test_predictions.csv"
METRICS_FILE = BASE_DIR / "reports" / "model_metrics.json"

st.set_page_config(
    page_title="DemandIQ | Demand Forecasting",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)


# -------------------- STYLING --------------------

st.markdown("""
<style>
.block-container {
    padding-top: 1.8rem;
    padding-bottom: 2rem;
}
[data-testid="stMetric"] {
    background: #172338;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #293951;
}
[data-testid="stMetricLabel"] {
    color: #AAB8CC;
}
[data-testid="stMetricValue"] {
    color: #FFFFFF;
}
section[data-testid="stSidebar"] {
    background: #101B2D;
}
div[data-testid="stTabs"] button {
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)


# -------------------- DATA --------------------

@st.cache_data
def load_forecast():
    if not FORECAST_FILE.exists():
        raise FileNotFoundError("Future forecast file is missing.")
    df = pd.read_csv(FORECAST_FILE)
    required = {
        "date", "store", "sku", "product_name",
        "category", "forecast_units"
    }
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing forecast columns: {sorted(missing)}")

    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["forecast_units"] = pd.to_numeric(
        df["forecast_units"], errors="coerce"
    )
    df = df.dropna(subset=["date", "forecast_units"])
    return df


@st.cache_data
def load_predictions():
    if not PREDICTIONS_FILE.exists():
        return pd.DataFrame()

    df = pd.read_csv(PREDICTIONS_FILE)
    return df


@st.cache_data
def load_metrics():
    if not METRICS_FILE.exists():
        return {}
    with open(METRICS_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


try:
    with st.spinner("Loading DemandIQ analytics..."):
        forecast_df = load_forecast()
        predictions_df = load_predictions()
        metrics = load_metrics()
except Exception as error:
    st.error(f"Unable to load dashboard data: {error}")
    st.info("Run the forecasting scripts first, then refresh the app.")
    st.stop()


# -------------------- SIDEBAR --------------------

st.sidebar.title("📊 DemandIQ")
st.sidebar.caption("Retail Demand Intelligence Platform")
st.sidebar.divider()

st.sidebar.subheader("Analytics Filters")

stores = sorted(forecast_df["store"].dropna().unique())
categories = sorted(forecast_df["category"].dropna().unique())

selected_stores = st.sidebar.multiselect(
    "Select Stores",
    stores,
    default=stores,
)

selected_categories = st.sidebar.multiselect(
    "Select Categories",
    categories,
    default=categories,
)

filtered = forecast_df[
    forecast_df["store"].isin(selected_stores)
    & forecast_df["category"].isin(selected_categories)
].copy()

if filtered.empty:
    st.warning("No data matches the selected filters.")
    st.stop()

st.sidebar.divider()
st.sidebar.caption("Forecast horizon: 30 days")
st.sidebar.caption("Data type: Synthetic retail demonstration data")

if st.sidebar.button("Refresh dashboard", use_container_width=True):
    st.cache_data.clear()
    st.rerun()


# -------------------- HEADER --------------------

st.title("DemandIQ")
st.markdown(
    "### Intelligent Retail Demand Forecasting & Inventory Planning"
)
st.caption(
    "Forecast future product demand, explore store performance "
    "and support inventory replenishment decisions."
)

st.divider()


# -------------------- KPIs --------------------

total_demand = filtered["forecast_units"].sum()
avg_daily_demand = filtered.groupby("date")["forecast_units"].sum().mean()
product_count = filtered["sku"].nunique()
store_count = filtered["store"].nunique()
peak_day = filtered.groupby("date")["forecast_units"].sum().idxmax()

c1, c2, c3, c4 = st.columns(4)

c1.metric("Forecast Demand", f"{total_demand:,.0f} units")
c2.metric("Average Daily Demand", f"{avg_daily_demand:,.1f} units")
c3.metric("Products Tracked", product_count)
c4.metric("Stores Covered", store_count)

st.caption(f"Peak forecast demand date: {peak_day.strftime('%d %b %Y')}")


# -------------------- TABS --------------------

overview, explorer, planner, inventory, performance = st.tabs([
    "Executive Overview",
    "Demand Explorer",
    "Forecast Planner",
    "Inventory Optimizer",
    "Model Performance",
])


# -------------------- OVERVIEW --------------------

with overview:
    st.subheader("Demand Forecast Overview")

    daily = (
        filtered.groupby("date", as_index=False)["forecast_units"]
        .sum()
    )

    fig = px.area(
        daily,
        x="date",
        y="forecast_units",
        title="Projected Daily Demand",
        labels={
            "date": "Forecast Date",
            "forecast_units": "Demand (Units)",
        },
    )
    fig.update_layout(hovermode="x unified")
    st.plotly_chart(fig, use_container_width=True)

    left, right = st.columns(2)

    with left:
        category_data = (
            filtered.groupby("category", as_index=False)["forecast_units"]
            .sum()
            .sort_values("forecast_units", ascending=False)
        )
        fig = px.bar(
            category_data,
            x="category",
            y="forecast_units",
            title="Demand by Category",
            labels={"forecast_units": "Forecast Units"},
        )
        st.plotly_chart(fig, use_container_width=True)

    with right:
        store_data = (
            filtered.groupby("store", as_index=False)["forecast_units"]
            .sum()
            .sort_values("forecast_units", ascending=False)
        )
        fig = px.bar(
            store_data,
            x="store",
            y="forecast_units",
            title="Demand by Store",
            labels={"forecast_units": "Forecast Units"},
        )
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Top Products by Forecast Demand")
    top_products = (
        filtered.groupby(
            ["sku", "product_name"], as_index=False
        )["forecast_units"]
        .sum()
        .sort_values("forecast_units", ascending=False)
        .head(10)
    )
    st.dataframe(top_products, use_container_width=True, hide_index=True)


# -------------------- EXPLORER --------------------

with explorer:
    st.subheader("Product-Level Demand Analysis")

    products = sorted(filtered["product_name"].dropna().unique())
    selected_product = st.selectbox("Select Product", products)

    product_data = filtered[
        filtered["product_name"] == selected_product
    ]

    fig = px.line(
        product_data.groupby("date", as_index=False)["forecast_units"].sum(),
        x="date",
        y="forecast_units",
        markers=True,
        title=f"Demand Trend: {selected_product}",
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Detailed Forecast Records")
    st.dataframe(
        product_data.sort_values("date"),
        use_container_width=True,
        hide_index=True,
    )


# -------------------- FORECAST PLANNER --------------------

with planner:
    st.subheader("30-Day Forecast Planner")

    min_date = filtered["date"].min().date()
    max_date = filtered["date"].max().date()

    date_range = st.date_input(
        "Select Forecast Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date,
    )

    if isinstance(date_range, tuple) and len(date_range) == 2:
        start_date, end_date = date_range
        planned = filtered[
            filtered["date"].dt.date.between(start_date, end_date)
        ]
    else:
        planned = filtered[
            filtered["date"].dt.date == date_range
        ]

    st.metric(
        "Demand in Selected Period",
        f"{planned['forecast_units'].sum():,.1f} units",
    )

    st.dataframe(
        planned.sort_values(["date", "store", "sku"]),
        use_container_width=True,
        hide_index=True,
    )

    st.download_button(
        "Download Forecast CSV",
        data=planned.to_csv(index=False).encode("utf-8"),
        file_name="demand_forecast.csv",
        mime="text/csv",
    )


# -------------------- INVENTORY OPTIMIZER --------------------

with inventory:
    st.subheader("Inventory Replenishment Planner")

    st.caption(
        "Planning assumptions: 7-day lead time and 20% safety-stock buffer. "
        "These are illustrative assumptions, not supplier-specific settings."
    )

    lead_time = st.number_input(
        "Supplier Lead Time (Days)",
        min_value=1,
        max_value=60,
        value=7,
    )

    safety_buffer = st.slider(
        "Safety Stock Buffer (%)",
        min_value=0,
        max_value=100,
        value=20,
    )

    inventory_data = (
        filtered.groupby(
            ["store", "sku", "product_name", "category"],
            as_index=False,
        )["forecast_units"]
        .sum()
    )

    days = max(filtered["date"].nunique(), 1)
    inventory_data["avg_daily_demand"] = (
        inventory_data["forecast_units"] / days
    )

    inventory_data["safety_stock"] = (
        inventory_data["avg_daily_demand"]
        * lead_time
        * safety_buffer / 100
    )

    inventory_data["recommended_stock"] = (
        inventory_data["avg_daily_demand"] * lead_time
        + inventory_data["safety_stock"]
    ).round(0).astype(int)

    inventory_data["suggested_reorder_qty"] = (
        inventory_data["recommended_stock"]
    )

    st.metric(
        "Estimated Replenishment Units",
        f"{inventory_data['suggested_reorder_qty'].sum():,.0f}",
    )

    st.dataframe(
        inventory_data.sort_values(
            "suggested_reorder_qty", ascending=False
        ),
        use_container_width=True,
        hide_index=True,
    )

    st.download_button(
        "Download Replenishment Plan",
        data=inventory_data.to_csv(index=False).encode("utf-8"),
        file_name="inventory_replenishment_plan.csv",
        mime="text/csv",
    )


# -------------------- MODEL PERFORMANCE --------------------

with performance:
    st.subheader("Forecast Model Evaluation")

    if metrics:
        metric_cols = st.columns(3)

        for col, key, label in zip(
            metric_cols,
            ["MAE", "RMSE", "WAPE_percent"],
            ["Mean Absolute Error", "Root Mean Squared Error", "WAPE"],
        ):
            value = metrics.get(key)
            if value is not None:
                suffix = "%" if key == "WAPE_percent" else ""
                col.metric(label, f"{value:,.3f}{suffix}")

        st.caption(
            f"Training rows: {metrics.get('train_rows', 'N/A')} | "
            f"Testing rows: {metrics.get('test_rows', 'N/A')} | "
            f"Training cutoff: {metrics.get('train_cutoff', 'N/A')}"
        )
    else:
        st.info("Model metrics file is not available.")

    if not predictions_df.empty:
        st.subheader("Test Prediction Data")
        st.dataframe(
            predictions_df.head(500),
            use_container_width=True,
            hide_index=True,
        )

        st.download_button(
            "Download Test Predictions",
            data=predictions_df.to_csv(index=False).encode("utf-8"),
            file_name="test_predictions.csv",
            mime="text/csv",
        )
    else:
        st.info("Test predictions file is not available.")

    st.caption(
        "Evaluation metrics are calculated on a chronological holdout set. "
        "Forecast quality should be assessed against a suitable business baseline."
    )


# -------------------- FOOTER --------------------

st.divider()
st.caption(
    "DemandIQ | Automated Demand Forecasting System | "
    "Demonstration using synthetic retail data"
)
