import pandas as pd
from pathlib import Path

file_path = Path("data/processed/employment_equity_merged.csv")

if not file_path.exists():
    raise FileNotFoundError(f"Dataset not found: {file_path}")

df = pd.read_csv(file_path)

print("\nPROCESSED DATASET REVIEW")
print("=" * 60)

print(f"Rows: {df.shape[0]:,}")
print(f"Columns: {df.shape[1]}")

print("\nCOLUMN NAMES")
print("-" * 60)

for column in df.columns:
    print(f"{column}: {df[column].dtype}")

print("\nMISSING VALUES")
print("-" * 60)

missing = df.isnull().sum()
print(missing[missing > 0].to_string() if missing.any() else "No missing values.")

print("\nDUPLICATE RECORDS")
print("-" * 60)
print(f"Exact duplicate rows: {df.duplicated().sum():,}")

print("\nSAMPLE RECORDS")
print("-" * 60)
print(df.head(5).to_string(index=False))

print("\nANALYSIS COMPLETE")
