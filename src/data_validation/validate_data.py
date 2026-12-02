import pandas as pd
from pathlib import Path

# --------------------------------------------------
# 1. File configuration
# --------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parents[2]

DATA_FILE = (
    PROJECT_DIR
    / "data"
    / "processed"
    / "employment_equity_cleaned.csv"
)

OUTPUT_DIR = PROJECT_DIR / "outputs" / "tables"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------
# 2. Load dataset
# --------------------------------------------------

df = pd.read_csv(DATA_FILE)

print("\nEMPLOYMENT EQUITY DATA VALIDATION")
print("=" * 50)

# --------------------------------------------------
# 3. Define expected columns
# --------------------------------------------------

workforce_columns = [
    "african_female",
    "african_male",
    "coloured_female",
    "coloured_male",
    "indian_female",
    "indian_male",
    "white_female",
    "white_male",
    "foreign_female",
    "foreign_male",
]

required_columns = [
    "ee_ref",
    "submission_year",
    "occupation_level",
    "total_employees",
    *workforce_columns,
]

missing_columns = [
    column for column in required_columns
    if column not in df.columns
]

if missing_columns:
    raise ValueError(
        f"Missing required columns: {missing_columns}"
    )

# --------------------------------------------------
# 4. Structural validation
# --------------------------------------------------

checks = {}

checks["Total records"] = len(df)
checks["Unique employers"] = df["ee_ref"].nunique()
checks["Reporting years"] = df["submission_year"].nunique()
checks["Occupational levels"] = df["occupation_level"].nunique()

checks["Duplicate business keys"] = df.duplicated(
    subset=["ee_ref", "submission_year", "occupation_level"]
).sum()

# --------------------------------------------------
# 5. Workforce validation
# --------------------------------------------------

checks["Missing total workforce values"] = (
    df["total_employees"].isna().sum()
)

checks["Negative total workforce values"] = (
    (df["total_employees"] < 0).sum()
)

checks["Missing demographic values"] = (
    df[workforce_columns].isna().sum().sum()
)

checks["Negative demographic values"] = (
    (df[workforce_columns] < 0).sum().sum()
)

# Compare demographic totals with reported workforce
demographic_total = df[workforce_columns].sum(axis=1)

checks["Demographic total mismatches"] = (
    demographic_total != df["total_employees"]
).sum()

# --------------------------------------------------
# 6. Employer-year structure
# --------------------------------------------------

employer_year_counts = (
    df.groupby(["ee_ref", "submission_year"])
    .size()
)

checks["Employer-year groups"] = len(employer_year_counts)

checks["Employer-year groups with != 7 records"] = (
    (employer_year_counts != 7).sum()
)

# --------------------------------------------------
# 7. Display results
# --------------------------------------------------

for check, result in checks.items():
    print(f"{check:<45} {result}")

# --------------------------------------------------
# 8. Export validation results
# --------------------------------------------------

results = pd.DataFrame(
    checks.items(),
    columns=["Validation Check", "Result"]
)

results.to_csv(
    OUTPUT_DIR / "data_validation_results.csv",
    index=False
)

print("\nValidation results exported successfully.")
print(f"Location: {OUTPUT_DIR / 'data_validation_results.csv'}")

