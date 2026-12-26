"""Step 3: Excel workbook with the data, formula-driven summary tables and native charts."""
from pathlib import Path
import pandas as pd
from openpyxl import Workbook
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[1]
HEAD = PatternFill("solid", fgColor="1F3A5F")
WHITE = Font(color="FFFFFF", bold=True)
MONEY, PCT = '$#,##0;-$#,##0', '0.0%'

def header(ws, row, col, values):
    for i, v in enumerate(values):
        c = ws.cell(row, col + i, v)
        c.fill, c.font = HEAD, WHITE

def main():
    df = pd.read_csv(ROOT / "data/processed/sales_clean.csv", parse_dates=["date"])
    wb = Workbook()
    dash = wb.active
    dash.title = "Dashboard"
    calc = wb.create_sheet("Summary")
    data = wb.create_sheet("Data")

    header(data, 1, 1, list(df.columns))
    for row in df.itertuples(index=False):
        data.append(list(row))
    n = len(df) + 1
    col = {c: get_column_letter(i + 1) for i, c in enumerate(df.columns)}
    for c, L in col.items():
        data.column_dimensions[L].width = 17
    for cell in data[col["date"]][1:]:
        cell.number_format = "yyyy-mm-dd"
    data.freeze_panes = "A2"
    data.auto_filter.ref = data.dimensions

    rng = lambda c: f"Data!${col[c]}$2:${col[c]}${n}"

    # Summary tables: every number is a live SUMIFS over the Data sheet
    row, blocks = 1, {}
    for title, field, items in [
        ("Segment", "segment", list(df.groupby("segment").profit.sum().sort_values(ascending=False).index)),
        ("Country", "country", list(df.groupby("country").sales.sum().sort_values(ascending=False).index)),
        ("Product", "product", list(df.groupby("product").profit.sum().sort_values(ascending=False).index)),
        ("Discount band", "discount_band", ["No Discount", "Low", "Medium", "High"]),
        ("Month", "month", sorted(df.date.dt.to_period("M").unique())),
    ]:
        header(calc, row, 1, [title, "Sales", "Profit", "Margin %"])
        first = row + 1
        for item in items:
            row += 1
            if field == "month":
                calc.cell(row, 1, item.strftime("%b %Y"))
                crit = (f'{rng("date")},">="&DATE({item.year},{item.month},1),'
                        f'{rng("date")},"<"&DATE({item.year},{item.month}+1,1)')
            else:
                calc.cell(row, 1, item)
                crit = f'{rng(field)},$A{row}'
            calc.cell(row, 2, f'=SUMIFS({rng("sales")},{crit})').number_format = MONEY
            calc.cell(row, 3, f'=SUMIFS({rng("profit")},{crit})').number_format = MONEY
            calc.cell(row, 4, f'=IFERROR(C{row}/B{row},0)').number_format = PCT
        blocks[field] = (first, row)
        row += 2
    for L, w in zip("ABCD", (28, 18, 18, 12)):
        calc.column_dimensions[L].width = w

    # Dashboard
    dash.sheet_view.showGridLines = False
    dash["A1"] = "Sales Performance Dashboard (Sep 2013 - Dec 2014)"
    dash["A1"].font = Font(size=18, bold=True, color="1F3A5F")
    kpis = [("Total Sales", f"=SUM({rng('sales')})", MONEY),
            ("Total Profit", f"=SUM({rng('profit')})", MONEY),
            ("Profit Margin", "=C4/A4", PCT),
            ("Units Sold", f"=SUM({rng('units_sold')})", '#,##0'),
            ("Discounts", f"=SUM({rng('discounts')})", MONEY)]
    for i, (name, formula, fmt) in enumerate(kpis):
        c = 1 + i * 2
        for r, value in ((3, name), (4, formula)):
            dash.merge_cells(start_row=r, start_column=c, end_row=r, end_column=c + 1)
            cell = dash.cell(r, c, value)
            cell.alignment = Alignment(horizontal="center")
        dash.cell(3, c).fill, dash.cell(3, c).font = HEAD, WHITE
        dash.cell(4, c).font = Font(size=16, bold=True)
        dash.cell(4, c).number_format = fmt
    for i in range(1, 11):
        dash.column_dimensions[get_column_letter(i)].width = 14

    def chart(field, value_col, title, anchor, kind=BarChart, horizontal=False, fmt='$#,##0.0,,"M"', width=12.5):
        first, last = blocks[field]
        ch = kind()
        ch.title, ch.width, ch.height, ch.legend = title, width, 7, None
        if horizontal:
            ch.type = "bar"
        ch.add_data(Reference(calc, min_col=value_col, min_row=first - 1, max_row=last), titles_from_data=True)
        ch.set_categories(Reference(calc, min_col=1, min_row=first, max_row=last))
        ch.x_axis.delete = ch.y_axis.delete = False
        ch.y_axis.number_format = fmt
        if field == "country":
            ch.y_axis.scaling.min = 0
        ch.x_axis.tickLblPos = "low"
        s = ch.series[0]
        if kind is BarChart:
            s.graphicalProperties.solidFill = "2A78D6"
            s.invertIfNegative = False
        else:
            s.graphicalProperties.line.solidFill = "2A78D6"
            s.smooth = False
        dash.add_chart(ch, anchor)

    chart("segment", 3, "Profit by segment", "A6", horizontal=True)
    chart("product", 3, "Profit by product", "F6")
    chart("country", 2, "Sales by country", "A21", horizontal=True)
    chart("discount_band", 4, "Profit margin by discount band", "F21", fmt="0%")
    chart("month", 2, "Monthly sales", "A36", kind=LineChart, width=25)

    dash.page_setup.orientation = "landscape"
    dash.page_setup.fitToWidth = dash.page_setup.fitToHeight = 1
    dash.sheet_properties.pageSetUpPr.fitToPage = True
    wb.save(ROOT / "excel/Sales_Dashboard.xlsx")

if __name__ == "__main__":
    main()
