from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "daily_demand.csv"

def main():
    rng = np.random.default_rng(42)
    dates = pd.date_range("2024-01-01", "2025-12-31", freq="D")
    stores = {"Pune Central": 1.15, "Ahilyanagar": 0.82, "Nashik Road": 0.95, "Mumbai West": 1.28}
    products = [
        ("SKU001", "Rice 5kg", "Grocery", 420, 1.2),
        ("SKU002", "Wheat Flour 5kg", "Grocery", 260, 1.0),
        ("SKU003", "Cooking Oil 1L", "Grocery", 155, 1.4),
        ("SKU004", "Milk 1L", "Dairy", 62, 2.8),
        ("SKU005", "Tea 500g", "Beverages", 245, 0.8),
        ("SKU006", "Coffee 200g", "Beverages", 185, 0.7),
        ("SKU007", "Detergent 1kg", "Home Care", 135, 0.9),
        ("SKU008", "Shampoo sachet pack", "Personal Care", 110, 0.75),
    ]
    rows = []
    for store, store_factor in stores.items():
        for pi, (sku, name, category, price, base) in enumerate(products):
            level = base * store_factor * rng.uniform(0.88, 1.12)
            phase = rng.uniform(0, 2*np.pi)
            for i, date in enumerate(dates):
                weekly = 1 + 0.16*np.sin(2*np.pi*date.dayofweek/7 + phase)
                annual = 1 + 0.10*np.sin(2*np.pi*i/365.25 + pi*0.4)
                trend = 1 + 0.00025*i
                promo = int(rng.random() < (0.075 if date.month in [10, 11, 12] else 0.045))
                discount = rng.uniform(0.05, 0.22) if promo else 0
                selling_price = round(price * (1-discount), 2)
                holiday = int((date.month, date.day) in [(1,1),(8,15),(10,2),(12,25)])
                mean = level * weekly * annual * trend * (1.18 if holiday else 1) * (selling_price/price)**(-1.25) * (1+0.55*promo)
                units = max(0, int(rng.poisson(max(mean, 0.1))))
                rows.append((date, store, sku, name, category, selling_price, promo, holiday, units))
    out = pd.DataFrame(rows, columns=["date","store","sku","product_name","category","selling_price_inr","promotion","holiday","units_sold"])
    OUT.parent.mkdir(parents=True, exist_ok=True)
    out.to_csv(OUT, index=False)
    print(f"Generated {len(out):,} rows -> {OUT}")

if __name__ == "__main__":
    main()
