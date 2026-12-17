# Excel Sales Dashboard

An interactive sales performance dashboard in Excel: pick a region and every figure and chart updates. Built only with formulas, so it works in any recent Excel without macros or Power Pivot.

![Preview](images/preview.png)

## What it shows

- Revenue, gross profit, units sold and gross margin
- Performance by product category
- Trend by period
- Region filter (all regions or one of Marmara, Ege, İç Anadolu, Akdeniz)

Totals for the sample data (synthetic, 120 rows: period x region x category):

| Revenue | Gross profit | Units | Margin |
|---:|---:|---:|---:|
| 14,621,720 TL | 4,688,740 TL | 3,708 | 32.1% |

## Workbook

`outputs/Portfoy_02_Satis_Dashboard.xlsx`

| Sheet | Contents |
|---|---|
| Dashboard | KPI cards, region selector, category and trend charts |
| Hesaplamalar | SUMIFS-based calculations the dashboard reads from |
| Satış Verisi | the data table (rows 7-126); replace values here and the dashboard recalculates. For more rows, extend the SUMIFS ranges in Hesaplamalar |

![Dashboard sheet](images/dashboard.png)

## Python check

The same figures are recalculated in Python so the workbook can be checked against an independent calculation:

```bash
python run.py --demo
```

This regenerates the sample data (fixed seed), writes the totals by region, category and period to `outputs/`, and checks that the region totals add up. Python 3.10+, standard library only.
