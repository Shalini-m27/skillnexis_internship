import pandas as pd
import numpy as np

# 1. Load the original dataset
df = pd.read_csv("data.csv")

print("Original dataset shape:", df.shape)
print("\nMissing values before cleaning:")
print(df.isnull().sum())

# 2. Standardize and convert the Date column
date_text = (
    df["Date"]
    .astype("string")
    .str.strip()
    .str.strip("'\"")
)

# Convert YYYYMMDD dates and standardize separators
date_text = date_text.str.replace(
    r"^(\d{4})(\d{2})(\d{2})$",
    r"\1-\2-\3",
    regex=True
).str.replace("/", "-", regex=False)

df["Date"] = pd.to_datetime(
    date_text,
    format="%Y-%m-%d",
    errors="coerce"
)

# 3. Remove duplicate rows
duplicates_removed = df.duplicated().sum()
df = df.drop_duplicates()

print("\nDuplicate rows removed:", duplicates_removed)

# 4. Handle missing values
missing_calories = df["Calories"].isnull().sum()
calories_median = df["Calories"].median()

df["Calories"] = df["Calories"].fillna(calories_median)

# Remove rows where Date is missing or invalid
missing_dates = df["Date"].isnull().sum()
df = df.dropna(subset=["Date"])

print("Missing Calories values filled:", missing_calories)
print("Rows removed due to missing/invalid Date:", missing_dates)

# 5. Filter invalid or inconsistent records
before_filter = len(df)

df = df[
    (df["Duration"].between(30, 120)) &
    (df["Pulse"] <= df["Maxpulse"])
].copy()

filtered_rows = before_filter - len(df)
print("Rows removed by filtering:", filtered_rows)

# 6. Create new columns
df["Calories_per_minute"] = (
    df["Calories"] / df["Duration"]
).round(2)

df["Heart_Rate_Gap"] = df["Maxpulse"] - df["Pulse"]

df["Duration_Category"] = np.where(
    df["Duration"] >= 60,
    "Long session",
    "Short session"
)

# 7. Sort the dataset by date
df = df.sort_values("Date").reset_index(drop=True)

# 8. Check the cleaned dataset
print("\nCleaned dataset:")
print(df.head())

print("\nMissing values after cleaning:")
print(df.isnull().sum())

print("\nFinal dataset shape:", df.shape)

# 9. Export the cleaned dataset
df.to_csv("cleaned_exercise_data.csv", index=False)

print("\nCleaned dataset saved successfully!")
