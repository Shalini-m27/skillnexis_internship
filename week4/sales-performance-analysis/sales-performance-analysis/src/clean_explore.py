"""Step 1: clean the raw sheet, validate it and write an exploration summary."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/sample_data.xlsx"
CLEAN = ROOT / "data/processed/sales_clean.csv"

def main():
    # keep_default_na=False: "None" is a real discount band, not a missing value.
    df = pd.read_excel(RAW, keep_default_na=False, na_values=[""])
    log = [f"Raw shape: {df.shape[0]} rows x {df.shape[1]} columns"]

    df.columns = df.columns.str.strip().str.replace(" ", "_").str.lower()  # ' Sales' has a leading space
    log.append(f"Missing values: {int(df.isna().sum().sum())}")
    log.append(f"Duplicate rows: {int(df.duplicated().sum())}")

    for col in ["segment", "country", "product", "discount_band", "month_name"]:
        df[col] = df[col].str.strip()
    df["discount_band"] = df["discount_band"].replace("None", "No Discount")
    df["date"] = pd.to_datetime(df["date"])

    # Arithmetic checks: stop if the source columns do not reconcile.
    checks = {
        "gross_sales = units_sold x sale_price": df.gross_sales - df.units_sold * df.sale_price,
        "sales = gross_sales - discounts": df.sales - (df.gross_sales - df.discounts),
        "profit = sales - cogs": df.profit - (df.sales - df.cogs),
    }
    for name, diff in checks.items():
        assert diff.abs().max() < 0.01, f"Check failed: {name}"
        log.append(f"Check passed: {name}")

    df["profit_margin_pct"] = (df.profit / df.sales * 100).round(2)
    df["discount_pct"] = (df.discounts / df.gross_sales * 100).round(2)
    df["is_loss"] = (df.profit < 0).astype(int)
    df["quarter"] = "Q" + df.date.dt.quarter.astype(str)

    log.append(f"Date range: {df.date.min():%b %Y} to {df.date.max():%b %Y}")
    log.append(f"Loss-making rows: {int(df.is_loss.sum())}")
    log.append("\nNumeric summary:\n" + df[["units_sold", "sale_price", "sales", "profit", "discount_pct"]].describe().round(2).to_string())
    for col in ["segment", "country", "product", "discount_band"]:
        log.append(f"\nRows by {col}:\n" + df[col].value_counts().to_string())

    df.to_csv(CLEAN, index=False, date_format="%Y-%m-%d")
    (ROOT / "outputs/exploration_summary.txt").write_text("\n".join(log))
    print("\n".join(log[:7]))

if __name__ == "__main__":
    main()
