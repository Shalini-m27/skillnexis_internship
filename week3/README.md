# Week 3 – Data Cleaning Using Pandas

## 📌 Project Overview

This project focuses on cleaning and preprocessing a messy dataset using Python and Pandas as part of the **SkillNexis Data Science with Python Internship – Week 3**.

The objective is to handle missing values, remove duplicate records, filter invalid data, create new columns, and prepare a clean dataset for further analysis.

## 🎯 Objectives

- Understand and inspect a raw dataset.
- Identify and handle missing values.
- Remove duplicate records.
- Filter rows based on conditions.
- Create new calculated columns.
- Export the cleaned dataset into CSV format.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- VS Code

## 📂 Project Files

| File Name | Description |
|---|---|
| `data.csv` | Original dataset |
| `pandas_data_cleaning.py` | Python code for data cleaning |
| `cleaned_exercise_data.csv` | Final cleaned dataset |
| `README.md` | Project documentation |

## 🔍 Tasks Performed

### 1. Data Inspection
- Loaded the dataset using Pandas.
- Checked dataset dimensions and column information.
- Identified missing values.

### 2. Handling Missing Values
- Filled missing Calories values using the median.
- Removed rows with missing or invalid dates.

### 3. Removing Duplicates
- Identified and removed duplicate records using `drop_duplicates()`.

### 4. Filtering Rows
- Filtered exercise duration between 30 and 120 minutes.
- Removed inconsistent records where Pulse was greater than Maxpulse.

### 5. Creating New Columns

Created the following calculated columns:

- `Calories_per_minute` – Calories burned per minute.
- `Heart_Rate_Gap` – Difference between Maxpulse and Pulse.
- `Duration_Category` – Categorized exercise sessions as Short session or Long session.

### 6. Exporting Cleaned Data
- Sorted records by date.
- Exported the cleaned dataset using `to_csv()`.

## 📊 Data Cleaning Results

| Description | Result |
|---|---:|
| Original Records | 32 |
| Duplicate Records Removed | 1 |
| Missing Date Rows Removed | 1 |
| Invalid Rows Filtered | 2 |
| Missing Calories Values Filled | 2 |
| Final Records | 28 |

Final Dataset: **28 rows × 8 columns**

## 💡 Key Learnings

- Practical data cleaning using Pandas.
- Handling missing values with `fillna()`.
- Removing duplicates using `drop_duplicates()`.
- Filtering data using conditional statements.
- Creating calculated columns.
- Working with date formats.
- Exporting cleaned datasets.

## 🚀 Conclusion

This project provided practical experience in data cleaning and preprocessing using Python Pandas
