import pandas as pd
from pathlib import Path

# Load processed workforce data
df = pd.read_csv("data/processed/workforce_long.csv")

# KwaZulu-Natal Provincial Department of Education
employer_ref = "aa49efde7c5a2d453c9ad70aaf824b8b"

# Select employer and comparison years
df = df[
    (df["ee_ref"] == employer_ref)
    & (df["submission_year"].isin([2018, 2019]))
].copy()

# Calculate female employee counts
female_columns = [
    "african_female",
    "coloured_female",
    "indian_female",
    "white_female",
    "foreign_female",
]

df["female_employees"] = df[female_columns].sum(axis=1)

# Aggregate workforce by occupational category and year
summary = (
    df.groupby(["occupation_level", "submission_year"])
    .agg(
        total_employees=("total_employees", "sum"),
        female_employees=("female_employees", "sum"),
    )
    .reset_index()
)

summary["female_representation"] = (
    summary["female_employees"]
    / summary["total_employees"].replace(0, pd.NA)
) * 100

# Reshape for year-on-year comparison
comparison = summary.pivot(
    index="occupation_level",
    columns="submission_year",
    values=[
        "total_employees",
        "female_employees",
        "female_representation",
    ],
)

comparison.columns = [
    f"{metric}_{year}" for metric, year in comparison.columns
]

comparison = comparison.reset_index()

# Calculate changes
for metric in ["total_employees", "female_employees"]:
    comparison[f"{metric}_change"] = (
        comparison[f"{metric}_2019"]
        - comparison[f"{metric}_2018"]
    )

comparison["female_representation_change_pp"] = (
    comparison["female_representation_2019"]
    - comparison["female_representation_2018"]
)

# Sort by largest increase in workforce
comparison = comparison.sort_values(
    "total_employees_change",
    ascending=False,
)

print("\n" + "=" * 105)
print("KZN DEPARTMENT OF EDUCATION: OCCUPATIONAL PROFILE")
print("2018 VS 2019")
print("=" * 105)

print(
    comparison[
        [
            "occupation_level",
            "total_employees_2018",
            "total_employees_2019",
            "total_employees_change",
            "female_employees_2018",
            "female_employees_2019",
            "female_employees_change",
            "female_representation_2018",
            "female_representation_2019",
            "female_representation_change_pp",
        ]
    ].round(2).to_string(index=False)
)

print("\n" + "=" * 105)
print("OVERALL EMPLOYER WORKFORCE")
print("=" * 105)

overall = (
    df.groupby("submission_year")
    .agg(
        total_employees=("total_employees", "sum"),
        female_employees=("female_employees", "sum"),
    )
)

overall["female_representation"] = (
    overall["female_employees"] / overall["total_employees"]
) * 100

print(overall.round(2).to_string())

print("\nAnalysis complete.")
