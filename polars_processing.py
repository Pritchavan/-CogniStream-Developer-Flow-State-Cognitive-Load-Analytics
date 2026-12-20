
"""
CogniStream - Polars Data Processing
Transforms cleaned developer activity data using Polars.
"""

from pathlib import Path
import polars as pl

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "processed" / "cleaned_activity.csv"
OUTPUT_DIR = BASE_DIR / "data" / "processed"
OUTPUT_FILE = OUTPUT_DIR / "polars_activity.csv"


def process_dataset():
    print("\n===== COGNISTREAM POLARS PROCESSING =====")

    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Cleaned dataset not found: {INPUT_FILE}. "
            "Run data_cleaning.py first."
        )

    # Load cleaned data
    df = pl.read_csv(INPUT_FILE, try_parse_dates=True)

    print("\nOriginal Dataset Shape:")
    print(df.shape)

    # Calculate additional analytics columns
    df = df.with_columns([
        (
            pl.col("coding_duration") /
            (pl.col("coding_duration") + pl.col("break_duration"))
            * 100
        ).round(2).alias("coding_percentage"),

        (
            pl.col("context_switches") +
            pl.col("interruptions")
        ).alias("total_disruptions"),

        pl.when(pl.col("context_switches") <= 2)
        .then(pl.lit("Low"))
        .when(pl.col("context_switches") <= 5)
        .then(pl.lit("Medium"))
        .otherwise(pl.lit("High"))
        .alias("context_switch_level")
    ])

    # Sort records
    df = df.sort(["developer_id", "start_time"])

    # Save transformed dataset
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    df.write_csv(OUTPUT_FILE)

    print("\nTransformed Dataset Shape:")
    print(df.shape)

    print("\nNew Analytics Columns:")
    print([
        "coding_percentage",
        "total_disruptions",
        "context_switch_level"
    ])

    print("\nDataset Preview:")
    print(df.head(5))

    print("\nOutput saved to:")
    print(OUTPUT_FILE)

    print("\n===== POLARS PROCESSING COMPLETED =====")


if __name__ == "__main__":
    process_dataset()
