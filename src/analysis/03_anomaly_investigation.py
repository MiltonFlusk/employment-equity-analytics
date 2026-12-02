import pandas as pd
from pathlib import Path

DATA_DIR = Path("data/raw")

df = pd.read_csv(DATA_DIR / "ee_profile_all.csv")

business_columns = [
    "submission_year",
    "ee_ref",
    "occupation_level"
]

demographic_columns = [
    col for col in df.columns
    if col not in business_columns
]

df["total_employees"] = df[demographic_columns].sum(axis=1)

df["all_zero"] = df["total_employees"].eq(0)


print("\n" + "=" * 75)
print("1. OCCUPATIONAL CATEGORIES BY YEAR")
print("=" * 75)

year_category = pd.crosstab(
    df["submission_year"],
    df["occupation_level"]
)

print(year_category.to_string())


print("\n" + "=" * 75)
print("2. ZERO-COUNT RECORDS BY OCCUPATIONAL CATEGORY")
print("=" * 75)

zero_summary = (
    df.groupby("occupation_level")
    .agg(
        total_records=("ee_ref", "size"),
        zero_records=("all_zero", "sum"),
        total_employees=("total_employees", "sum")
    )
)

zero_summary["zero_percentage"] = (
    zero_summary["zero_records"]
    / zero_summary["total_records"] * 100
).round(2)

print(zero_summary.to_string())


print("\n" + "=" * 75)
print("3. ZERO-COUNT RECORDS BY YEAR")
print("=" * 75)

year_zero = (
    df.groupby("submission_year")
    .agg(
        total_records=("ee_ref", "size"),
        zero_records=("all_zero", "sum"),
        total_employees=("total_employees", "sum")
    )
)

year_zero["zero_percentage"] = (
    year_zero["zero_records"]
    / year_zero["total_records"] * 100
).round(2)

print(year_zero.to_string())


print("\n" + "=" * 75)
print("4. DEMOGRAPHIC COLUMN TOTALS")
print("=" * 75)

print(
    df[demographic_columns]
    .sum()
    .sort_values(ascending=False)
    .to_string()
)

print("\n" + "=" * 75)
print("ANOMALY INVESTIGATION COMPLETE")
print("=" * 75)
