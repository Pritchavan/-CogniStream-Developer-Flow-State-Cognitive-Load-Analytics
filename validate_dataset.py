
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
FILE_PATH = BASE_DIR / "data" / "raw" / "developer_activity.csv"

df = pd.read_csv(FILE_PATH)

print("\n===== COGNISTREAM DATA VALIDATION =====")

print("\n1. Dataset Shape:")
print(df.shape)

print("\n2. Column Names:")
print(df.columns.tolist())

print("\n3. Data Types:")
print(df.dtypes)

print("\n4. Missing Values:")
print(df.isnull().sum())

print("\n5. Duplicate Records:")
print(df.duplicated().sum())

print("\n6. Unique Developers:")
print(df["developer_id"].nunique())

print("\n7. Activity Categories:")
print(df["activity_type"].value_counts())

print("\n8. Dataset Summary:")
print(df.describe(include="all"))

print("\n===== VALIDATION COMPLETED =====")
