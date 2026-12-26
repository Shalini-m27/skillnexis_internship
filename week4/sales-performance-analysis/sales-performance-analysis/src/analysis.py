"""Step 2: run the SQL queries, cross-check with pandas, run a discount scenario, draw charts."""
import re, sqlite3
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
TABLES, CHARTS = ROOT / "outputs/tables", ROOT / "outputs/charts"
BLUE, RED, INK, GRID = "#2a78d6", "#e34948", "#222222", "#e5e5e5"
money = FuncFormatter(lambda v, _: f"{'-' if v < 0 else ''}${abs(v)/1e6:.1f}M")

def run_sql(df):
    con = sqlite3.connect(":memory:")
    df.to_sql("sales", con, index=False)
    text = (ROOT / "sql/queries.sql").read_text()
    out = {}
    for name, query in re.findall(r"-- name: (\w+)\n(.*?;)", text, re.S):
        out[name] = pd.read_sql(query, con)
        out[name].to_csv(TABLES / f"{name}.csv", index=False)
    return out

def discount_scenario(df):
    """Cap discount rates per segment, assuming units sold do not change."""
    caps = {"Enterprise": 0.0, "Small Business": 0.09}
    new = df.discounts.copy()
    for seg, cap in caps.items():
        m = df.segment == seg
        new[m] = df.discounts[m].clip(upper=df.gross_sales[m] * cap)
    rows = []
    for seg in caps:
        m = df.segment == seg
        now = df.profit[m].sum()
        rows.append({"segment": seg, "discount_cap_pct": caps[seg] * 100, "current_profit": round(now, 2),
                     "scenario_profit": round(now + (df.discounts[m] - new[m]).sum(), 2)})
    res = pd.DataFrame(rows)
    res.to_csv(TABLES / "discount_scenario.csv", index=False)
    return res

def bar(table, label, value, title, fname, fmt=money):
    t = table.sort_values(value)
    fig, ax = plt.subplots(figsize=(8, 4.2))
    bars = ax.barh(t[label], t[value], color=[RED if v < 0 else BLUE for v in t[value]], height=0.65)
    text = [fmt(v, None) for v in t[value]]
    ax.bar_label(bars, labels=text, padding=4, color=INK, fontsize=9)
    ax.xaxis.set_major_formatter(fmt)
    ax.margins(x=0.16)
    ax.axvline(0, color="#888888", lw=0.8)
    finish(fig, ax, title, fname, "x")

def finish(fig, ax, title, fname, grid):
    ax.set_title(title, loc="left", fontsize=12, color=INK, fontweight="bold")
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.grid(axis=grid, color=GRID)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)
    fig.tight_layout()
    fig.savefig(CHARTS / fname, dpi=160)
    plt.close(fig)

def main():
    df = pd.read_csv(ROOT / "data/processed/sales_clean.csv", parse_dates=["date"])
    q = run_sql(df)

    # Cross-check SQL against pandas
    pdg = df.groupby("segment")[["sales", "profit"]].sum()
    sqlg = q["by_segment"].set_index("segment")[["sales", "profit"]].loc[pdg.index]
    assert (pdg - sqlg).abs().to_numpy().max() < 0.01
    print("SQL and pandas totals match")

    pct = FuncFormatter(lambda v, _: f"{v:.1f}%")
    bar(q["by_segment"], "segment", "profit", "Enterprise is the only loss-making segment", "profit_by_segment.png")
    bar(q["by_product"], "product", "profit", "Paseo earns the most profit", "profit_by_product.png")
    bar(q["by_country"], "country", "sales", "Sales are spread evenly across five countries", "sales_by_country.png")
    bar(q["by_discount_band"], "discount_band", "margin_pct", "Profit margin falls as discounts rise", "margin_by_discount.png", pct)

    m = q["monthly_trend"]
    x = pd.to_datetime(m.month)
    fig, ax = plt.subplots(figsize=(8, 4.2))
    for col, color in (("sales", BLUE), ("profit", "#eb6834")):
        ax.plot(x, m[col], color=color, lw=2, marker="o", ms=4, label=col.title())
    ax.yaxis.set_major_formatter(money)
    ax.set_ylim(0)
    ax.legend(frameon=False)
    ax.xaxis.set_major_formatter(matplotlib.dates.DateFormatter("%b\n%y"))
    ax.set_xticks(x)
    ax.tick_params(axis="x", labelsize=8)
    finish(fig, ax, "Monthly sales peak in October and December 2014", "monthly_trend.png", "y")

    print(discount_scenario(df).to_string(index=False))
    for name in ("kpi_summary", "like_for_like_sep_dec", "loss_rows"):
        print(q[name].to_string(index=False))

if __name__ == "__main__":
    main()
