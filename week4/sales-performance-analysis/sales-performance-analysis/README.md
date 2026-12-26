# Sales Performance Analysis: End-to-End Case Study

Data Analytics Internship, Week 4. Cleaning in Python, analysis in SQL and pandas, visualisation in Excel and Power BI.

## Key results (Sep 2013 to Dec 2014)
| Sales | Profit | Margin | Units sold | Discounts |
|---|---|---|---|---|
| $118.73M | $16.89M | 14.2% | 1,125,806 | $9.21M |

- Government delivers 67% of profit.
- Enterprise loses $0.61M; all loss-making records are Enterprise with Medium or High discounts.
- Margin falls from 21.9% (no discount) to 9.1% (High).
- Sep-Dec sales grew 36.9% year on year.

![Profit by segment](outputs/charts/profit_by_segment.png)
![Margin by discount band](outputs/charts/margin_by_discount.png)

## Deliverables
- [Final report (PDF)](reports/Final_Report.pdf)
- [Stakeholder summary](reports/Stakeholder_Summary.md)
- [Excel dashboard](excel/Sales_Dashboard.xlsx)
- [Power BI measures and build guide](powerbi/BUILD_GUIDE.md)
- [SQL queries](sql/queries.sql)

## Run it
```
pip install -r requirements.txt
python src/run_all.py
```

## Structure
```
data/raw, data/processed   source file and cleaned CSV
src/                       cleaning, analysis, Excel and report scripts
sql/                       SQL queries
outputs/                   charts, result tables, exploration summary
excel/  powerbi/  reports/ deliverables
```

**Author:** Shalini M · [GitHub](https://github.com/Shalini-m27) · [LinkedIn](https://linkedin.com/in/shalini-m-13105a372)
