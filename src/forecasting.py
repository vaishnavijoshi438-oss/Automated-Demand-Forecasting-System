from pathlib import Path
import json
import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor, RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "daily_demand.csv"
MODEL_DIR = ROOT / "models"
REPORT_DIR = ROOT / "reports"
MODEL_PATH = MODEL_DIR / "demand_model.joblib"
METRICS_PATH = REPORT_DIR / "model_metrics.json"
PREDICTIONS_PATH = REPORT_DIR / "test_predictions.csv"

KEYS = ["store", "sku"]
FEATURES = [
    "store", "sku", "category", "selling_price_inr", "promotion", "holiday",
    "day_of_week", "day_of_month", "month", "quarter", "week_of_year",
    "is_weekend", "lag_1", "lag_7", "lag_14", "lag_28",
    "rolling_mean_7", "rolling_mean_28", "rolling_std_7"
]
CAT_FEATURES = ["store", "sku", "category"]

def build_features(raw: pd.DataFrame) -> pd.DataFrame:
    df = raw.copy()
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values(KEYS + ["date"]).reset_index(drop=True)
    g = df.groupby(KEYS, sort=False)["units_sold"]
    for lag in [1, 7, 14, 28]:
        df[f"lag_{lag}"] = g.shift(lag)
    df["rolling_mean_7"] = df.groupby(KEYS)["units_sold"].transform(lambda s: s.shift(1).rolling(7).mean())
    df["rolling_mean_28"] = df.groupby(KEYS)["units_sold"].transform(lambda s: s.shift(1).rolling(28).mean())
    df["rolling_std_7"] = df.groupby(KEYS)["units_sold"].transform(lambda s: s.shift(1).rolling(7).std())
    df["day_of_week"] = df["date"].dt.dayofweek
    df["day_of_month"] = df["date"].dt.day
    df["month"] = df["date"].dt.month
    df["quarter"] = df["date"].dt.quarter
    df["week_of_year"] = df["date"].dt.isocalendar().week.astype(int)
    df["is_weekend"] = (df["date"].dt.dayofweek >= 5).astype(int)
    df[CAT_FEATURES] = df[CAT_FEATURES].astype(str)
    return df.dropna(subset=FEATURES + ["units_sold"])

def main():
    MODEL_DIR.mkdir(exist_ok=True)
    REPORT_DIR.mkdir(exist_ok=True)
    raw = pd.read_csv(DATA, parse_dates=["date"])
    feat = build_features(raw)
    cutoff = feat["date"].quantile(0.80)
    train = feat[feat["date"] <= cutoff].copy()
    test = feat[feat["date"] > cutoff].copy()

    X_train, y_train = train[FEATURES], train["units_sold"]
    X_test, y_test = test[FEATURES], test["units_sold"]

    model = HistGradientBoostingRegressor(
        max_iter=220, learning_rate=0.07, max_leaf_nodes=25,
        l2_regularization=1.0, random_state=42
    )
    # Encode categorical values as category codes consistently across the full feature set.
    all_values = {}
    for col in CAT_FEATURES:
        values = sorted(feat[col].astype(str).unique().tolist())
        all_values[col] = values
        mapping = {v: i for i, v in enumerate(values)}
        X_train[col] = X_train[col].map(mapping).astype("int64")
        X_test[col] = X_test[col].map(mapping).fillna(-1).astype("int64")

    model.fit(X_train, y_train)
    pred = np.maximum(0, model.predict(X_test))
    mae = float(mean_absolute_error(y_test, pred))
    rmse = float(np.sqrt(mean_squared_error(y_test, pred)))
    wape = float(np.abs(y_test.to_numpy()-pred).sum() / max(y_test.sum(), 1) * 100)

    joblib.dump({"model": model, "features": FEATURES, "category_maps": all_values}, MODEL_PATH)
    result = test[["date","store","sku","product_name","category","units_sold"]].copy()
    result["predicted_units"] = pred.round(2)
    result.to_csv(PREDICTIONS_PATH, index=False)
    metrics = {"MAE": round(mae, 3), "RMSE": round(rmse, 3), "WAPE_percent": round(wape, 2),
               "train_rows": int(len(train)), "test_rows": int(len(test)),
               "train_cutoff": str(cutoff.date())}
    METRICS_PATH.write_text(json.dumps(metrics, indent=2))
    print("Model training completed.")
    print(json.dumps(metrics, indent=2))
    print(f"Model saved: {MODEL_PATH}")
    print(f"Test predictions saved: {PREDICTIONS_PATH}")

if __name__ == "__main__":
    main()
