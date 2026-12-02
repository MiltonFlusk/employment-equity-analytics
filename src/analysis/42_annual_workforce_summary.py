import pandas as pd
from pathlib import Path

# Load cleaned dataset
df = pd.read_csv("data/processed/employment_equity_cleaned.csv")

# Aggregate workforce by year
annual = (
    df.groupby("submission_year")
    .agg(
        total_workforce=("total_employees", "sum"),
        employers=("ee_ref", "nunique"),
        occupation_records=("occupation_level", "count")
    )
    .reset_index()
)

# Calculate year-on-year change
annual["workforce_change"] = (
    annual["total_workforce"].diff()
)

annual["workforce_change_pct"] = (
    annual["total_workforce"].pct_change() * 100
)

# Calculate female workforce
female_columns = [
    "african_female",
    "coloured_female",
    "foreign_female",
    "indian_female",
    "white_female"
]

annual_female = (
    df.groupby("submission_year")[female_columns]
    .sum()
    .sum(axis=1)
)

annual["female_workforce"] = (
    annual["submission_year"].map(annual_female)
)

annual["female_representation_pct"] = (
    annual["female_workforce"]
    / annual["total_workforce"] * 100
)

# Save output
output_dir = Path("data/processed/summaries")
output_dir.mkdir(parents=True, exist_ok=True)

output_path = output_dir / "annual_workforce_summary.csv"

annual.to_csv(output_path, index=False)

# Display results
print("\nANNUAL WORKFORCE SUMMARY")
print("=" * 90)

print(annual.round(2).to_string(index=False))

print("\nSUMMARY STATISTICS")
print("-" * 90)

print(
    f"Total workforce across all years: "
    f"{annual['total_workforce'].sum():,}"
)

print(
    f"Average annual workforce: "
    f"{annual['total_workforce'].mean():,.2f}"
)

print(
    f"Average female representation: "
    f"{annual['female_representation_pct'].mean():.2f}%"
)

print(f"\nSaved to: {output_path}")
print("\nAnalysis complete.")
