"""Example 1 - Power BI "Python script" DATA SOURCE: build a calendar table.

Almost every Power BI report needs a calendar (date) table. Instead of building one
by hand, a few lines of pandas can do it.

How to use it in Power BI Desktop:
  Home > Get data > More... > Other > Python script > Connect
  Paste this whole script, press OK, then tick the table called "calendar".

Power BI shows every pandas DataFrame in the script as a table you can load.
"""
import pandas as pd

# Change these two dates to the period your report needs.
start = "2026-01-01"
end = "2026-12-31"

dates = pd.date_range(start, end, freq="D")

calendar = pd.DataFrame({"Date": dates})
calendar["Year"] = calendar["Date"].dt.year
calendar["Quarter"] = "Q" + calendar["Date"].dt.quarter.astype(str)
calendar["MonthNumber"] = calendar["Date"].dt.month
calendar["MonthName"] = calendar["Date"].dt.strftime("%B")
calendar["YearMonth"] = calendar["Date"].dt.strftime("%Y-%m")
calendar["Weekday"] = calendar["Date"].dt.strftime("%A")
calendar["IsWeekend"] = calendar["Date"].dt.dayofweek >= 5     # Saturday = 5, Sunday = 6

# Things to try:
#  1. Add a "WeekNumber" column (hint: calendar["Date"].dt.isocalendar().week).
#  2. Add a "FinancialYear" column that starts in April.
