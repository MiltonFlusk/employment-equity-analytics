import pandas as pd
from pathlib import Path

# Load cleaned dataset
df = pd.read_csv("data/processed/employment_equity_cleaned.csv")

# Aggregate workforce by employer and year
employer_year = (
    df.groupby(["ee_ref", "submission_year"])
    .agg(
        total_workforce=("total_employees", "sum"),
        employer_name=("employer_name", "first"),
        province=("province", "first"),
        industry_sector=("industry_sector", "first")
    )
    .reset_index()
)

# Calculate employer-level workforce statistics
employer_summary = (
    employer_year.groupby("ee_ref")
    .agg(
        employer_name=("employer_name", "first"),
        province=("province", "first"),
        industry_sector=("industry_sector", "first"),
        average_workforce=("total_workforce", "mean"),
        minimum_workforce=("total_workforce", "min"),
        maximum_workforce=("total_workforce", "max"),
        first_year_workforce=("total_workforce", "first"),
        latest_year_workforce=("total_workforce", "last"),
        reporting_years=("submission_year", "nunique")
    )
    .reset_index()
)

# Calculate absolute and percentage change
employer_summary["workforce_change"] = (
    employer_summary["latest_year_workforce"]
    - employer_summary["first_year_workforce"]
)

employer_summary["workforce_change_pct"] = (
    employer_summary["workforce_change"]
    / employer_summary["first_year_workforce"].replace(0, pd.NA)
) * 100

# Sort by average workforce
employer_summary = employer_summary.sort_values(
    "average_workforce",
    ascending=False
)

# Save outputs
output_dir = Path("data/processed/summaries")
output_dir.mkdir(parents=True, exist_ok=True)

employer_year.to_csv(
    output_dir / "employer_year_workforce.csv",
    index=False
)

employer_summary.to_csv(
    output_dir / "employer_workforce_summary.csv",
    index=False
)

# Display results
print("\nEMPLOYER WORKFORCE SUMMARY")
print("=" * 85)

print(f"Employers analysed: {len(employer_summary):,}")

print("\nTOP 10 EMPLOYERS BY AVERAGE WORKFORCE")
print("-" * 85)

print(
    employer_summary[
        [
            "employer_name",
            "average_workforce",
            "first_year_workforce",
            "latest_year_workforce",
            "workforce_change_pct"
        ]
    ].head(10).round(2).to_string(index=False)
)

print("\nWORKFORCE GROWTH")
print("-" * 85)

print(
    employer_summary.sort_values(
        "workforce_change_pct",
        ascending=False
    )[
        [
            "employer_name",
            "workforce_change",
            "workforce_change_pct"
        ]
    ].head(10).round(2).to_string(index=False)
)

print("\nWORKFORCE DECLINE")
print("-" * 85)

print(
    employer_summary.sort_values(
        "workforce_change_pct"
    )[
        [
            "employer_name",
            "workforce_change",
            "workforce_change_pct"
        ]
    ].head(10).round(2).to_string(index=False)
)

print("\nFILES SAVED")
print("- employer_year_workforce.csv")
print("- employer_workforce_summary.csv")

print("\nAnalysis complete.")
