import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
rows = 120

df = pd.DataFrame({
    "order_id": [f"ORD-{1000 + i}" for i in range(rows)],
    "order_date": pd.date_range("2026-10-01", periods=rows, freq="6h").strftime("%Y-%m-%d"),
    "store_region": rng.choice(["North", "South", "East", "West", "south ", "NORTH"], size=rows),
    "category": rng.choice(["Electronics", "Apparel", "Home", "Groceries"], size=rows),
    "product_name": rng.choice(
        ["USB-C Hub", "Cotton Tee", "LED Lamp", "Coffee Beans", "Notebook", "Headphones"],
        size=rows,
    ),
    "quantity": rng.integers(1, 6, size=rows).astype(float),
    "unit_price": np.round(rng.uniform(5.0, 120.0, size=rows), 2),
    "payment_method": rng.choice(["UPI", "Card", "Cash", "Wallet"], size=rows),
    "is_returned": rng.choice([False, False, False, True], size=rows),
})

# Inject realistic messy data to practice cleaning
df.loc[4, "quantity"] = np.nan
df.loc[19, "unit_price"] = np.nan
df = pd.concat([df, df.iloc[[2]]], ignore_index=True)  # duplicate row

df.to_csv("retail_sales.csv", index=False)
print("Saved retail_sales.csv with shape:", df.shape)