"""Example 3 - Power BI PYTHON VISUAL: sales per month, one line per region.

How to use it in Power BI Desktop:
  1. Load the cleaned sales table (see example 2).
  2. In the Visualizations pane click the "Py" icon (Python visual) and enable it.
  3. Drag these fields into the visual's Values box: Month, Region, Sales.
  4. Paste this script into the Python script editor below the report and press Run.

Power BI gives the script the dragged fields as a DataFrame named "dataset".
Python visuals can only draw with matplotlib, and the script must end with plt.show().
"""
import matplotlib.pyplot as plt

# Add up Sales for each Month and Region, then put the regions side by side as columns.
table = dataset.groupby(["Month", "Region"])["Sales"].sum().unstack("Region").fillna(0)

fig, ax = plt.subplots(figsize=(9, 4.5))
table.plot(ax=ax, marker="o")

ax.set_title("Sales by month and region")
ax.set_xlabel("Month")
ax.set_ylabel("Sales")
ax.yaxis.set_major_formatter(lambda value, position: f"{value:,.0f}")   # 12,000 instead of 12000
ax.grid(alpha=0.3)
ax.legend(title="Region")
plt.setp(ax.get_xticklabels(), rotation=45, ha="right")

plt.tight_layout()
plt.show()

# Things to try:
#  1. Change the chart to bars: table.plot(kind="bar", ...)
#  2. Show only one product by filtering the dataset before grouping.
