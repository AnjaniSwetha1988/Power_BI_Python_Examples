"""Example 2 - Power Query "Run Python script" step: clean a messy sales table.

How to use it in Power BI Desktop:
  1. Home > Get data > Text/CSV, pick sales_sample.csv, then click "Transform Data".
  2. In the Power Query window: Transform tab > Run Python script.
  3. Paste this script and press OK.
  4. In the result, click "Table" next to the table called "cleaned".

Power BI hands your current table to the script in a DataFrame named "dataset".
"""
import pandas as pd

df = dataset.copy()          # work on a copy so the original stays untouched

# Tidy the text columns: remove extra spaces and use Capital Letters.
df["Region"] = df["Region"].str.strip().str.title()
df["Product"] = df["Product"].str.strip().str.title()

# Turn the Date text into real dates. Bad dates become empty, and we drop those rows.
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
df = df.dropna(subset=["Date"])

# Missing units count as 0.
df["Units"] = df["Units"].fillna(0)

# Remove rows that appear twice.
df = df.drop_duplicates()

# New columns.
df["Sales"] = df["Units"] * df["UnitPrice"]
df["Profit"] = df["Sales"] - df["Units"] * df["UnitCost"]
df["Month"] = df["Date"].dt.strftime("%Y-%m")

cleaned = df.reset_index(drop=True)      # Power BI loads this DataFrame

# Things to try:
#  1. Add a "ProfitMargin" column (Profit divided by Sales, but watch out for Sales = 0).
#  2. Remove rows where Units is 0 instead of keeping them.
