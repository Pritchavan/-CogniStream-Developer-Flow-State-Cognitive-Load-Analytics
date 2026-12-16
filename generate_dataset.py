
import pandas as pd
import random
from datetime import datetime, timedelta
from pathlib import Path

# Reproducible dataset
random.seed(42)

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "data" / "raw"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Dataset configuration
developers = [f"DEV_{i:03d}" for i in range(1, 11)]
task_categories = [
    "Frontend",
    "Backend",
    "Testing",
    "Debugging",
    "Documentation"
]

activity_records = []

start_date = datetime(2026, 12, 1, 9, 0)

# Generate 30 days of developer activity
for day in range(30):

    current_date = start_date + timedelta(days=day)

    for developer in developers:

        sessions_per_day = random.randint(2, 5)

        for session_number in range(sessions_per_day):

            session_start = current_date + timedelta(
                hours=random.randint(0, 7),
                minutes=random.randint(0, 59)
            )

            coding_duration = random.randint(25, 120)
            break_duration = random.randint(5, 30)

            session_end = session_start + timedelta(
                minutes=coding_duration
            )

            record = {
                "developer_id": developer,
                "session_id": f"{developer}_{day}_{session_number}",
                "start_time": session_start,
                "end_time": session_end,
                "coding_duration": coding_duration,
                "break_duration": break_duration,
                "task_category": random.choice(task_categories),
                "context_switches": random.randint(0, 8),
                "interruptions": random.randint(0, 6),
                "activity_type": random.choice(
                    ["Coding", "Debugging", "Testing", "Review"]
                )
            }

            activity_records.append(record)

# Convert to DataFrame
df = pd.DataFrame(activity_records)

# Save raw dataset
output_file = OUTPUT_DIR / "developer_activity.csv"
df.to_csv(output_file, index=False)

print("CogniStream Dataset Generated Successfully!")
print("-------------------------------------------")
print("Total Records:", len(df))
print("Total Developers:", df["developer_id"].nunique())
print("Dataset Location:", output_file)
print("\nDataset Preview:")
print(df.head())
