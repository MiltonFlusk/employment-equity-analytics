import pandas as pd

df = pd.read_csv("data/processed/employment_equity_merged.csv")

df = df[df["submission_year"] == 2024].copy()

female_columns = [
    "african_female",
    "coloured_female",
    "indian_female",
    "white_female",
    "foreign_female",
]

df["female_employees"] = df[female_columns].sum(axis=1)

# Aggregate each employer within each industry
employer_industry = (
    df.groupby(
        ["industry_sector", "ee_ref"],
        dropna=False
    )
    .agg(
        total_employees=("total_employees", "sum"),
        female_employees=("female_employees", "sum"),
    )
    .reset_index()
)

# Calculate industry totals
industry_totals = (
    employer_industry.groupby("industry_sector")
    .agg(
        total_employees=("total_employees", "sum"),
        female_employees=("female_employees", "sum"),
        employer_count=("ee_ref", "nunique"),
    )
    .reset_index()
)

industry_totals["female_rep_all"] = (
    industry_totals["female_employees"]
    / industry_totals["total_employees"]
) * 100

# Identify the largest employer in each industry
largest_employers = (
    employer_industry.sort_values(
        ["industry_sector", "total_employees"],
        ascending=[True, False]
    )
    .groupby("industry_sector")
    .first()
    .reset_index()
)

# Calculate industry results excluding the largest employer
remaining = industry_totals.merge(
    largest_employers[
        ["industry_sector", "ee_ref", "total_employees",
         "female_employees"]
    ],
    on="industry_sector",
    suffixes=("", "_largest")
)

remaining["remaining_workforce"] = (
    remaining["total_employees"]
    - remaining["total_employees_largest"]
)

remaining["remaining_female"] = (
    remaining["female_employees"]
    - remaining["female_employees_largest"]
)

remaining["female_rep_excl_largest"] = (
    remaining["remaining_female"]
    / remaining["remaining_workforce"]
) * 100

remaining["largest_employer_share"] = (
    remaining["total_employees_largest"]
    / remaining["total_employees"]
) * 100

remaining["representation_difference"] = (
    remaining["female_rep_all"]
    - remaining["female_rep_excl_largest"]
)

remaining = remaining.sort_values(
    "total_employees",
    ascending=False
)

print("\n" + "=" * 115)
print("INDUSTRY CONCENTRATION AND GENDER SENSITIVITY: 2024")
print("=" * 115)

print(
    remaining[
        [
            "industry_sector",
            "employer_count",
            "total_employees",
            "ee_ref",
            "largest_employer_share",
            "female_rep_all",
            "female_rep_excl_largest",
            "representation_difference",
        ]
    ].round(2).to_string(index=False)
)

print("\n" + "=" * 115)
print("INDUSTRIES MOST INFLUENCED BY THEIR LARGEST EMPLOYER")
print("=" * 115)

print(
    remaining.reindex(
        remaining["representation_difference"].abs()
        .sort_values(ascending=False).index
    )[
        [
            "industry_sector",
            "employer_count",
            "largest_employer_share",
            "female_rep_all",
            "female_rep_excl_largest",
            "representation_difference",
        ]
    ].head(10).round(2).to_string(index=False)
)

print("\nAnalysis complete.")
