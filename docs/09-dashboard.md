# Risk Dashboard (Power BI / Tableau)

Running [`src/risk_calc.py`](../src/risk_calc.py) creates [`output/risk_summary.csv`](../output/risk_summary.csv). It has one row per risk per stage (Inherent and Residual), which is the shape Power BI and Tableau work best with.

## Columns

| Column | Example | Use in the dashboard |
|---|---|---|
| risk_id | R5 | Label |
| risk | No monitoring or alerts... | Tooltip |
| asset | S3 / RDS / IAM | Filter |
| nist_function | Detect | Filter / colour |
| owner | IT / Cloud Security | Filter |
| target_phase | Days 0-30 | Filter / sort |
| stage | Inherent or Residual | Compare before vs after |
| likelihood | 5 | Heat map Y axis |
| impact | 5 | Heat map X axis |
| score | 25 | Bar length |
| rating | High | Colour |

## Planned visuals

1. **KPI cards:** total risk score (85 -> 37), number of High risks (3 -> 0), % reduction (56%)
2. **Before vs after bar chart:** score by risk ID, Inherent vs Residual side by side
3. **Heat map:** likelihood (rows) by impact (columns), filtered by stage
4. **Risk by NIST function:** total score per function (Govern, Protect, Detect)
5. **Slicers:** owner, target phase

## How to build it in Power BI Desktop

1. **Get data -> Text/CSV**, pick `output/risk_summary.csv`, then **Load**.
2. **KPI cards:** add a Card visual with `Sum of score`, then add `stage` as a filter set to Inherent. Copy it and set the filter to Residual.
3. **Bar chart:** Clustered bar chart, `risk_id` on the Y axis, `score` on the X axis, `stage` in the Legend.
4. **Heat map:** Matrix visual, `likelihood` in Rows (sort descending), `impact` in Columns, `Count of risk_id` in Values. Turn on conditional formatting for the background colour.
5. **Slicers:** add `stage`, `owner` and `target_phase`.
6. Save as `dashboard/bayfront_risk_dashboard.pbix` and add a screenshot to this page.

## How to build it in Tableau Public (free)

1. **Connect -> Text file**, pick `output/risk_summary.csv`.
2. **Bar chart:** drag `risk_id` to Rows, `score` to Columns, `stage` to Colour.
3. **Heat map:** `impact` to Columns, `likelihood` to Rows (both as dimensions), `CNT(risk_id)` to Colour, mark type Square.
4. Put both sheets on a **Dashboard**, add `stage` as a filter, and publish to Tableau Public.
5. Add the public link and a screenshot to this page.

## Screenshot

*Coming soon.*
