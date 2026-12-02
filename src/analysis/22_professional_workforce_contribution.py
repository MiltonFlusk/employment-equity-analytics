import pandas as pd
from pathlib import Path

# Load the processed workforce dataset
DATA_PATH = Path("data/processed/workforce_long.csv")
df = pd.read_csv(DATA_PATH)

# Select the professional and mid-management category
category = (
    "Professionally qualified and experienced specialists "
    "and mid-management"
)

df = df[df["occupation_level"] == category].copy()

# Select the two years being investigated
df = df[df["submission_year"].isin([2018, 2019])].copy()

# Calculate total and female workforce per employer
df["female_employees"] = (
    df["african_female"]
    + df["coloured_female"]
    + df["indian_female"]
    + df["white_female"]
    + df["foreign_female"]
)

df["total_employees"] = df["total_employees"]

# Retain the relevant columns
df = df[
    [
        "ee_ref",
        "submission_year",
        "female_employees",
        "total_employees",
    ]
]

# Reshape so that 2018 and 2019 values can be compared
comparison = df.pivot(
    index="ee_ref",
    columns="submission_year",
    values=["female_employees", "total_employees"],
)

comparison.columns = [
    f"{metric}_{year}" for metric, year in comparison.columns
]

comparison = comparison.reset_index()

# Calculate changes between 2018 and 2019
comparison["female_change"] = (
    comparison["female_employees_2019"]
    - comparison["female_employees_2018"]
)

comparison["workforce_change"] = (
    comparison["total_employees_2019"]
    - comparison["total_employees_2018"]
)

# Calculate female representation in each year
comparison["female_pct_2018"] = (
    comparison["female_employees_2018"]
    / comparison["total_employees_2018"].replace(0, pd.NA)
) * 100

comparison["female_pct_2019"] = (
    comparison["female_employees_2019"]
    / comparison["total_employees_2019"].replace(0, pd.NA)
) * 100

# Exclude employers without a valid workforce in both years
comparison = comparison.dropna(
    subset=[
        "female_employees_2018",
        "female_employees_2019",
        "total_employees_2018",
        "total_employees_2019",
    ]
).copy()

# Rank employers by their change in female employee numbers
comparison = comparison.sort_values(
    "female_change",
    ascending=False,
)

print("\n" + "=" * 90)
print("PROFESSIONAL WORKFORCE: FEMALE EMPLOYEE COUNT CHANGES")
print("=" * 90)

print(f"\nEmployers compared: {len(comparison)}")

print("\nOverall changes:")
print(f"Total female employees in 2018: {comparison['female_employees_2018'].sum():,.0f}")
print(f"Total female employees in 2019: {comparison['female_employees_2019'].sum():,.0f}")
print(f"Net change: {comparison['female_change'].sum():+,.0f}")

print("\nEmployers with an increase in female employee numbers:")
print((comparison["female_change"] > 0).sum())

print("Employers with a decrease:")
print((comparison["female_change"] < 0).sum())

print("Employers with no change:")
print((comparison["female_change"] == 0).sum())

print("\n" + "-" * 90)
print("TOP 10 EMPLOYERS BY INCREASE IN FEMALE EMPLOYEE NUMBERS")
print("-" * 90)

print(
    comparison[
        [
            "ee_ref",
            "female_employees_2018",
            "female_employees_2019",
            "female_change",
            "total_employees_2018",
            "total_employees_2019",
            "female_pct_2018",
            "female_pct_2019",
        ]
    ].head(10).round(2).to_string(index=False)
)

print("\n" + "-" * 90)
print("TOP 10 EMPLOYERS BY DECREASE IN FEMALE EMPLOYEE NUMBERS")
print("-" * 90)

print(
    comparison[
        [
            "ee_ref",
            "female_employees_2018",
            "female_employees_2019",
            "female_change",
            "total_employees_2018",
            "total_employees_2019",
            "female_pct_2018",
            "female_pct_2019",
        ]
    ].tail(10).sort_values("female_change").round(2).to_string(index=False)
)

print("\nAnalysis complete.")
