from pathlib import Path
import joblib
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "daily_demand.csv"
MODEL_PATH = ROOT / "models" / "demand_model.joblib"
OUT = ROOT / "reports" / "future_forecast.csv"
KEYS = ["store", "sku"]
FEATURES = [
    "store", "sku", "category", "selling_price_inr", "promotion", "holiday",
    "day_of_week", "day_of_month", "month", "quarter", "week_of_year",
    "is_weekend", "lag_1", "lag_7", "lag_14", "lag_28",
    "rolling_mean_7", "rolling_mean_28", "rolling_std_7"
]
CAT_FEATURES = ["store", "sku", "category"]

def main(horizon=30):
    bundle = joblib.load(MODEL_PATH)
    model, maps = bundle["model"], bundle["category_maps"]
    raw = pd.read_csv(DATA, parse_dates=["date"]).sort_values(KEYS + ["date"])
    rows = []
    last_date = raw["date"].max()
    for (store, sku), group in raw.groupby(KEYS):
        group = group.sort_values("date")
        history = group["units_sold"].astype(float).tolist()
        latest = group.iloc[-1]
        for step in range(1, horizon+1):
            date = last_date + pd.Timedelta(days=step)
            vals = {
                "store": store, "sku": sku, "category": str(latest["category"]),
                "selling_price_inr": float(latest["selling_price_inr"]),
                "promotion": 0, "holiday": int((date.month,date.day) in [(1,1),(8,15),(10,2),(12,25)]),
                "day_of_week": date.dayofweek, "day_of_month": date.day,
                "month": date.month, "quarter": date.quarter,
                "week_of_year": int(date.isocalendar().week), "is_weekend": int(date.dayofweek >= 5),
                "lag_1": history[-1], "lag_7": history[-7], "lag_14": history[-14], "lag_28": history[-28],
                "rolling_mean_7": float(np.mean(history[-7:])),
                "rolling_mean_28": float(np.mean(history[-28:])),
                "rolling_std_7": float(np.std(history[-7:], ddof=1))
            }
            x = pd.DataFrame([vals], columns=FEATURES)
            for col in CAT_FEATURES:
                x[col] = x[col].astype(str).map({v:i for i,v in enumerate(maps[col])}).fillna(0).astype(int)
            prediction = max(0, float(model.predict(x)[0]))
            history.append(prediction)
            rows.append((date,store,sku,latest["product_name"],latest["category"],round(prediction,2)))
    out = pd.DataFrame(rows, columns=["date","store","sku","product_name","category","forecast_units"])
    out.to_csv(OUT, index=False)
    print(f"Generated {len(out):,} forecast rows -> {OUT}")

if __name__ == "__main__":
    main()
