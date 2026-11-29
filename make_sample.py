"""Makes sales_sample.csv: fake sales data with a few deliberate problems to clean up in Power BI.

Run:  python make_sample.py
"""
from pathlib import Path

import numpy as np
import pandas as pd

rng = np.random.default_rng(7)
n = 90

df = pd.DataFrame({
    "Date": pd.date_range("2026-01-03", periods=n, freq="3D").strftime("%Y-%m-%d"),
    "Region": rng.choice(["North", "South", "East", "West"], n),
    "Product": rng.choice(["Laptop", "Monitor", "Keyboard", "Mouse"], n),
    "Units": rng.integers(1, 30, n).astype(float),
    "UnitPrice": rng.choice([899.0, 249.0, 59.0, 25.0], n),
    "UnitCost": rng.choice([700.0, 180.0, 35.0, 12.0], n),
})

# Deliberate mess:
df.loc[3, "Region"] = "  north "        # extra spaces and lower case
df.loc[8, "Product"] = "MONITOR"        # different capitalisation
df.loc[12, "Date"] = "not a date"       # bad date
df.loc[20, "Units"] = np.nan            # missing number
df = pd.concat([df, df.iloc[[5, 6]]], ignore_index=True)  # two duplicate rows

df.to_csv(Path(__file__).parent / "sales_sample.csv", index=False)
print("Created sales_sample.csv with", len(df), "rows")
