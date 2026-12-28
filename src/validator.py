from pathlib import Path

import pandas as pd

file_path = Path(__file__).resolve().parents[1] / "data" / "sample.csv"

df = pd.read_csv(file_path)

print("CSV Data Quality Checker")
print("-------------------------")
print(df)

# Calculate data quality metrics
row_count = len(df)
column_count = len(df.columns)
missing_values = df.isna().sum().sum()
duplicate_rows = df.duplicated().sum()

# Print data quality summary
print()
print("Data Quality Summary")
print("--------------------")
print("Rows:", row_count)
print("Columns:", column_count)
print("Missing values:", missing_values)
print("Duplicate rows:", duplicate_rows)
