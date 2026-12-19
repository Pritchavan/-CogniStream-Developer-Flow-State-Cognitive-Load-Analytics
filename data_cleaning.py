
"""
CogniStream - Data Cleaning Pipeline
Cleans raw developer activity data and saves processed data.
"""

from pathlib import Path
import pandas as pd

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_FILE = BASE_DIR / "data" / "raw" / "developer_activity.csv"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
OUTPUT_FILE = PROCESSED_DIR / "cleaned_activity.csv"


def clean_dataset():
    print("\n===== COGNISTREAM DATA CLEANING =====")

    # Check input file
    if not RAW_FILE.exists():
        raise FileNotFoundError(f"Raw dataset not found: {RAW_FILE}")

    # Load dataset
    df = pd.read_csv(RAW_FILE)
    print(f"\nOriginal records: {len(df)}")

    # Remove duplicate records
    duplicates = df.duplicated().sum()
    df = df.drop_duplicates()
    print(f"Duplicate records removed: {duplicates}")

    # Convert timestamps
    df["start_time"] = pd.to_datetime(df["start_time"], errors="coerce")
    df["end_time"] = pd.to_datetime(df["end_time"], errors="coerce")

    # Remove rows with missing critical values
    critical_columns = [
        "developer_id",
        "session_id",
        "start_time",
        "end_time",
        "coding_duration",
        "break_duration",
        "activity_type"
    ]

    missing_before = df[critical_columns].isna().any(axis=1).sum()
    df = df.dropna(subset=critical_columns)
    print(f"Records removed due to missing critical values: {missing_before}")

    # Remove invalid durations
    invalid_duration = (
        (df["coding_duration"] <= 0) |
        (df["break_duration"] < 0)
    )
    print(f"Invalid duration records removed: {invalid_duration.sum()}")
    df = df.loc[~invalid_duration].copy()

    # Remove invalid timestamps
    invalid_time = df["end_time"] <= df["start_time"]
    print(f"Invalid timestamp records removed: {invalid_time.sum()}")
    df = df.loc[~invalid_time].copy()

    # Standardize text columns
    text_columns = [
        "developer_id",
        "session_id",
        "task_category",
        "activity_type"
    ]

    for column in text_columns:
        df[column] = df[column].astype(str).str.strip()

    # Sort records
    df = df.sort_values(
        by=["developer_id", "start_time"]
    ).reset_index(drop=True)

    # Save cleaned dataset
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_FILE, index=False)

    print("\n===== CLEANING SUMMARY =====")
    print(f"Final records: {len(df)}")
    print(f"Final columns: {len(df.columns)}")
    print(f"Missing values remaining: {df.isna().sum().sum()}")
    print(f"Duplicate records remaining: {df.duplicated().sum()}")
    print(f"Output saved to: {OUTPUT_FILE}")
    print("\nData cleaning completed successfully!")


if __name__ == "__main__":
    clean_dataset()
