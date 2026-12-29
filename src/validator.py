from pathlib import Path

import pandas as pd


def load_csv(path):
    return pd.read_csv(path)


def calculate_quality_metrics(df):
    return {
        "row_count": len(df),
        "column_count": len(df.columns),
        "missing_values": df.isna().sum().sum(),
        "duplicate_rows": df.duplicated().sum(),
    }


def print_quality_report(df, metrics):
    print("CSV Data Quality Checker")
    print("-------------------------")
    print(df)

    print()
    print("Data Quality Summary")
    print("--------------------")
    print("Rows:", metrics["row_count"])
    print("Columns:", metrics["column_count"])
    print("Missing values:", metrics["missing_values"])
    print("Duplicate rows:", metrics["duplicate_rows"])
    

def main():
    # Define file path
    file_path = Path(__file__).resolve().parents[1] / "data" / "sample.csv"

    # Load CSV data
    df = load_csv(file_path)

    # Calculate data quality metrics
    metrics = calculate_quality_metrics(df)

    # Print data quality report
    print_quality_report(df, metrics)


if __name__ == "__main__":
    main()

