# Python in Power BI - three examples

Power BI can run Python in three places. There is one small example for each. The data is made up.

| Script | Where it goes in Power BI | What it does |
|--------|---------------------------|--------------|
| `1_calendar_table_data_source.py` | Get data > Other > **Python script** | Builds a calendar (date) table |
| `2_clean_sales_power_query.py` | Power Query > Transform > **Run Python script** | Cleans a messy sales table (spaces, bad dates, duplicates) and adds Sales / Profit columns |
| `3_sales_chart_python_visual.py` | A **Python visual** on the report page | Draws sales per month, one line per region |

Each file starts with step-by-step instructions. Use `sample_data/sales_sample.csv` for examples 2 and 3 (`make_sample.py` recreates it).

## One-time setup in Power BI Desktop
1. Install Python and then run `pip install pandas matplotlib` in a terminal.
2. In Power BI: **File > Options and settings > Options > Python scripting** and choose your Python folder.

## Check the scripts without Power BI
```bash
python try_scripts_outside_power_bi.py
```
This runs all three scripts on your computer, pretending to be Power BI, and saves the chart as `visual_preview.png`.

## Good to know
- Power BI gives your script a DataFrame called `dataset` (examples 2 and 3). Any DataFrame your script creates (like `calendar` or `cleaned`) appears as a table.
- Python visuals can only draw with matplotlib, and the script must end with `plt.show()`.
- The Power BI Service (online) has limits on Python, so these are mainly for Power BI Desktop.
- These scripts were tested outside Power BI only. They have not been pasted into Power BI itself.
