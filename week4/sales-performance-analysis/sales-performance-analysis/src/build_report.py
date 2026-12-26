"""Step 4: compile the final PDF report."""
from pathlib import Path
import pandas as pd
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.lib.utils import ImageReader
from reportlab.platypus import Image, KeepTogether, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

ROOT = Path(__file__).resolve().parents[1]
S = getSampleStyleSheet()
WIDTH = 17 * cm

def P(text, style="BodyText"):
    return Paragraph(text, S[style])

def bullets(items):
    return [Paragraph(i, S["BodyText"], bulletText="\u2022") for i in items]

def picture(path):
    w, h = ImageReader(str(path)).getSize()
    return Image(str(path), width=WIDTH, height=WIDTH * h / w)

def table(name, cols):
    df = pd.read_csv(ROOT / f"outputs/tables/{name}.csv")
    labels = {"sales": "Sales ($)", "profit": "Profit ($)", "margin_pct": "Margin %"}
    rows = [[labels.get(c, c.replace("_", " ").title()) for c in cols]]
    for _, r in df.iterrows():
        rows.append([f"{r[c]:.1f}" if c == "margin_pct" else f"{r[c]:,.0f}" if c in ("sales", "profit") else r[c] for c in cols])
    t = Table(rows, hAlign="LEFT")
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1f3a5f")),
                           ("TEXTCOLOR", (0, 0), (-1, 0), colors.white), ("FONTSIZE", (0, 0), (-1, -1), 9),
                           ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#cccccc")),
                           ("ALIGN", (1, 1), (-1, -1), "RIGHT")]))
    return KeepTogether(t)

def chart(name, note):
    return KeepTogether([picture(ROOT / f"outputs/charts/{name}.png"), P(note), Spacer(1, 10)])

def main():
    story = [P("Sales Performance Analysis: End-to-End Case Study", "Title"), P("Shalini M | Data Analytics Internship, Week 4"), Spacer(1, 8),
        P("1. Objective", "Heading2"),
        P("Find where sales and profit come from, what is reducing profit, and what the business should do next."),
        P("2. Data", "Heading2"),
        P("700 records and 16 columns covering 5 segments, 5 countries and 6 products from September 2013 to December 2014. Amounts are shown in dollars; the source file does not state a currency."),
        P("3. Cleaning and method", "Heading2")] + bullets([
        "Removed stray spaces from column names (the Sales column had a leading space).",
        "Kept the discount band \"None\" as a real category (renamed No Discount). Pandas reads it as missing by default.",
        "Found no missing values or duplicate rows, and verified the sales and profit arithmetic on every row.",
        "Added profit margin, discount rate, loss flag and quarter columns.",
        "Analysed with SQL (SQLite), cross-checked segment totals in pandas, and visualised with Python and Excel."]) + [
        P("4. Headline numbers", "Heading2"),
        P("Sales <b>$118.73M</b> | Profit <b>$16.89M</b> | Margin <b>14.2%</b> | Units <b>1,125,806</b> | Discounts <b>$9.21M</b>"),
        P("5. Findings", "Heading2"), P("Segments", "Heading3"),
        table("by_segment", ["segment", "sales", "profit", "margin_pct"]), Spacer(1, 8),
        chart("profit_by_segment", "Government delivers 67% of profit. Enterprise is loss-making: it sells at $125 with a unit cost of $120, leaving room for only a 4% discount."),
        chart("margin_by_discount", "Margin drops from 21.9% without discount to 9.1% with High discounts. All 58 loss-making records are Enterprise with Medium or High discounts."),
        P("Products and countries", "Heading3"), table("by_product", ["product", "sales", "profit", "margin_pct"]), Spacer(1, 8),
        chart("profit_by_product", "Paseo leads on sales and profit. Product margins are fairly close (12.6% to 15.9%)."),
        table("by_country", ["country", "sales", "profit", "margin_pct"]), Spacer(1, 8),
        chart("sales_by_country", "Sales are balanced. The USA sells the most but has the lowest margin."),
        
        KeepTogether([P("Trend", "Heading3"), chart("monthly_trend", "Comparing the same months (Sep-Dec), 2014 sales grew 36.9% and profit 40.1% over 2013. Full years are not comparable because 2013 has only four months.")]),
        P("6. Recommendations", "Heading2")] + bullets([
        "Stop Enterprise discounts (4% is only break-even), or review its price and cost.",
        "Cap Small Business discounts at 9%, with approval needed above that.",
        "Protect Government accounts and test growth in Channel Partners (73% margin, small base).",
        "Review discounting in the USA by segment."]) + [
        P("Scenario: no Enterprise discounts and a 9% cap for Small Business would add about $1.98M profit, assuming unchanged unit volumes. This is an upper-end estimate because some customers may buy less."),
        P("7. Limitations", "Heading2")] + bullets([
        "Only 16 months of data, so seasonality cannot be confirmed.",
        "The data shows an association between discounts and margin; it does not show how discounts affect demand.",
        "Unit costs are taken from the COGS column; overheads are not included."])
    shot = ROOT / "powerbi/dashboard_screenshot.png"
    if shot.exists():
        story += [PageBreak(), P("Appendix: Power BI dashboard", "Heading2"), picture(shot)]
    SimpleDocTemplate(str(ROOT / "reports/Final_Report.pdf"), pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm,
                      topMargin=1.6 * cm, bottomMargin=1.6 * cm, title="Sales Performance Analysis", author="Shalini M").build(story)

if __name__ == "__main__":
    main()
