import pandas as pd
from pathlib import Path

DATA_DIR = Path("data/raw")

df = pd.read_csv(DATA_DIR / "ee_profile_all.csv")

print("\n" + "=" * 70)
print("1. OCCUPATIONAL CATEGORY COUNTS BY YEAR")
print("=" * 70)

category_counts = (
    df.groupby("submission_year")["occupation_level"]
    .nunique()
)

print(category_counts.to_string())


print("\n" + "=" * 70)
print("2. RECORD COUNTS PER EMPLOYER AND YEAR")
print("=" * 70)

employer_year_counts = (
    df.groupby(["submission_year", "ee_ref"])
    .size()
)

print(employer_year_counts.describe().to_string())

print(
    "\nEmployers with other than seven records:",
    (employer_year_counts != 7).sum()
)


print("\n" + "=" * 70)
print("3. TEMPORARY CATEGORY BY YEAR")
print("=" * 70)

temporary = df[
    df["occupation_level"].str.contains(
        "temporary",
        case=False,
        na=False
    )
]

temporary_summary = (
    temporary.groupby(["submission_year", "occupation_level"])
    .agg(
        employers=("ee_ref", "nunique"),
        records=("ee_ref", "size")
    )
)

print(temporary_summary.to_string())


print("\n" + "=" * 70)
print("4. TOTAL WORKFORCE BY YEAR AND TEMPORARY CATEGORY")
print("=" * 70)

demographic_columns = [
    col for col in df.columns
    if col not in [
        "submission_year",
        "ee_ref",
        "occupation_level"
    ]
]

df["total_employees"] = df[demographic_columns].sum(axis=1)

temporary_totals = (
    df[df["occupation_level"].str.contains(
        "temporary",
        case=False,
        na=False
    )]
    .groupby(["submission_year", "occupation_level"])
    ["total_employees"]
    .sum()
)

print(temporary_totals.to_string())


print("\n" + "=" * 70)
print("VALIDATION COMPLETE")
print("=" * 70)
