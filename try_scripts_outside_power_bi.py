"""Runs the three example scripts on your computer, without Power BI, to check they work.

Power BI normally supplies a DataFrame called "dataset". Here we create it ourselves.

Run:  python try_scripts_outside_power_bi.py
"""
from pathlib import Path

import matplotlib
import pandas as pd

matplotlib.use("Agg")                    # draw into a file instead of opening a window
import matplotlib.pyplot as plt          # noqa: E402

here = Path(__file__).parent


def run(script_name, dataset=None):
    """Run a script the way Power BI does and return the variables it created."""
    code = (here / script_name).read_text(encoding="utf-8")
    scope = {"dataset": dataset}
    exec(compile(code, script_name, "exec"), scope)
    return scope


# Example 1
calendar = run("1_calendar_table_data_source.py")["calendar"]
print("Example 1: calendar table has", len(calendar), "rows and columns", list(calendar.columns))

# Example 2
raw = pd.read_csv(here / "sample_data" / "sales_sample.csv")
cleaned = run("2_clean_sales_power_query.py", raw)["cleaned"]
print(f"Example 2: {len(raw)} raw rows -> {len(cleaned)} cleaned rows")
print("  Regions:", sorted(cleaned["Region"].unique()))

# Example 3 - instead of showing the chart, save it as a picture
picture = here / "visual_preview.png"
plt.show = lambda: plt.gcf().savefig(picture, dpi=120)
run("3_sales_chart_python_visual.py", cleaned[["Month", "Region", "Sales"]])
print("Example 3: chart saved to", picture)
