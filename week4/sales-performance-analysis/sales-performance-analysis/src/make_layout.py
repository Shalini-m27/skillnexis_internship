"""Layout reference for the Power BI page (a Python mock-up, not a Power BI screenshot)."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
def main():
    fig = plt.figure(figsize=(14, 8.5))
    fig.text(0.03, 0.955, "Sales Performance Overview", fontsize=18, fontweight="bold")
    fig.text(0.97, 0.958, "LAYOUT REFERENCE (Python mock-up)", ha="right", fontsize=10, color="#666666")
    cards = [("Total Sales", "$118.73M"), ("Total Profit", "$16.89M"), ("Profit Margin", "14.23%"),
             ("Units Sold", "1.126M"), ("Discounts", "$9.21M")]
    for i, (k, v) in enumerate(cards):
        x = 0.03 + i * 0.19
        fig.add_artist(plt.Rectangle((x, 0.815), 0.175, 0.105, fill=False, ec="#cccccc", transform=fig.transFigure))
        fig.text(x + 0.0875, 0.885, k, ha="center", fontsize=10, color="#555555")
        fig.text(x + 0.0875, 0.835, v, ha="center", fontsize=19, fontweight="bold")
    fig.text(0.03, 0.775, "Slicers:   [ Year ]   [ Country ]   [ Segment ]", fontsize=11)
    charts = [("profit_by_segment", [0.02, 0.40, 0.32, 0.34]), ("profit_by_product", [0.34, 0.40, 0.32, 0.34]),
              ("sales_by_country", [0.66, 0.40, 0.32, 0.34]), ("margin_by_discount", [0.02, 0.02, 0.32, 0.36]),
              ("monthly_trend", [0.36, 0.02, 0.62, 0.36])]
    for name, box in charts:
        ax = fig.add_axes(box)
        ax.imshow(plt.imread(ROOT / f"outputs/charts/{name}.png"))
        ax.axis("off")
    fig.savefig(ROOT / "powerbi/dashboard_layout.png", dpi=150)

if __name__ == "__main__":
    main()
