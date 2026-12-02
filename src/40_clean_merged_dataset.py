import pandas as pd
from pathlib import Path

# --------------------------------------------------
# 1. Load source dataset
# --------------------------------------------------

input_path = Path("data/processed/employment_equity_merged.csv")

df = pd.read_csv(input_path)

print("\nSTARTING DATA CLEANING")
print("=" * 60)
print(f"Original rows: {len(df):,}")

# --------------------------------------------------
# 2. Standardise text fields
# --------------------------------------------------

text_columns = df.select_dtypes(include=["object", "str"]).columns

for column in text_columns:
    df[column] = df[column].apply(
        lambda value: value.strip() if isinstance(value, str) else value
    )

# --------------------------------------------------
# 3. Standardise occupational categories
# --------------------------------------------------

df["occupation_level"] = df["occupation_level"].replace({
    "Temporary": "Temporary employees"
})

# --------------------------------------------------
# 4. Validate demographic totals
# --------------------------------------------------

demographic_columns = [
    "african_female",
    "african_male",
    "coloured_female",
    "coloured_male",
    "foreign_female",
    "foreign_male",
    "indian_female",
    "indian_male",
    "white_female",
    "white_male"
]

df["calculated_total"] = df[demographic_columns].sum(axis=1)

df["total_matches"] = (
    df["total_employees"] == df["calculated_total"]
)

mismatches = df.loc[~df["total_matches"]]

# --------------------------------------------------
# 5. Remove temporary validation columns
# --------------------------------------------------

df = df.drop(columns=["calculated_total", "total_matches"])

# --------------------------------------------------
# 6. Save cleaned dataset
# --------------------------------------------------

output_dir = Path("data/processed")
output_dir.mkdir(parents=True, exist_ok=True)

output_path = output_dir / "employment_equity_cleaned.csv"

df.to_csv(output_path, index=False)

# --------------------------------------------------
# 7. Report results
# --------------------------------------------------

print("\nCLEANING RESULTS")
print("-" * 60)

print(f"Rows retained: {len(df):,}")

print(
    "Temporary category records:",
    (df["occupation_level"] == "Temporary employees").sum()
)

print(
    "Unique occupational categories:",
    df["occupation_level"].nunique()
)

print(f"Total mismatched workforce records: {len(mismatches):,}")

print("\nMISSING VALUES AFTER CLEANING")
print("-" * 60)

print(df.isna().sum()[df.isna().sum() > 0].to_string())

print(f"\nCleaned dataset saved to: {output_path}")

print("\nCLEANING COMPLETE")
