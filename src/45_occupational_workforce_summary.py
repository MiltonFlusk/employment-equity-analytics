import pandas as pd
from pathlib import Path

# Load cleaned dataset
df = pd.read_csv(
    "data/processed/employment_equity_cleaned.csv"
)

# Demographic columns
demographic_columns = [
    "african_female", "african_male",
    "coloured_female", "coloured_male",
    "foreign_female", "foreign_male",
    "indian_female", "indian_male",
    "white_female", "white_male"
]

female_columns = [
    "african_female",
    "coloured_female",
    "foreign_female",
    "indian_female",
    "white_female"
]

# Aggregate by year and occupational level
occupational = (
    df.groupby(
        ["submission_year", "occupation_level"]
    )
    .agg(
        total_workforce=("total_employees", "sum"),
        employers=("ee_ref", "nunique")
    )
    .reset_index()
)

# Aggregate female workforce
female = (
    df.groupby(
        ["submission_year", "occupation_level"]
    )[female_columns]
    .sum()
    .sum(axis=1)
    .reset_index(name="female_workforce")
)

occupational = occupational.merge(
    female,
    on=["submission_year", "occupation_level"]
)

# Calculate female representation
occupational["female_representation_pct"] = (
    occupational["female_workforce"]
    / occupational["total_workforce"]
) * 100

# Calculate annual share of total workforce
annual_totals = (
    occupational.groupby("submission_year")["total_workforce"]
    .sum()
    .reset_index(name="annual_workforce")
)

occupational = occupational.merge(
    annual_totals,
    on="submission_year"
)

occupational["workforce_share_pct"] = (
    occupational["total_workforce"]
    / occupational["annual_workforce"]
) * 100

# Sort and save
occupational = occupational.sort_values(
    ["submission_year", "occupation_level"]
)

output_dir = Path("data/processed/summaries")
output_dir.mkdir(parents=True, exist_ok=True)

output_path = (
    output_dir / "occupational_workforce_summary.csv"
)

occupational.to_csv(output_path, index=False)

# Display latest year
print("\nOCCUPATIONAL WORKFORCE SUMMARY")
print("=" * 100)

print("\n2024 OCCUPATIONAL PROFILE")
print("-" * 100)

latest = occupational[
    occupational["submission_year"] == 2024
]

print(
    latest[
        [
            "occupation_level",
            "total_workforce",
            "female_workforce",
            "female_representation_pct",
            "workforce_share_pct"
        ]
    ].round(2).to_string(index=False)
)

# Compare 2013 and 2024
print("\n2013–2024 WORKFORCE CHANGE")
print("-" * 100)

comparison = occupational[
    occupational["submission_year"].isin([2013, 2024])
].pivot(
    index="occupation_level",
    columns="submission_year",
    values="total_workforce"
)

comparison["absolute_change"] = (
    comparison[2024] - comparison[2013]
)

comparison["percentage_change"] = (
    comparison["absolute_change"]
    / comparison[2013]
) * 100

print(comparison.round(2).to_string())

print(f"\nSaved to: {output_path}")
print("\nAnalysis complete.")
