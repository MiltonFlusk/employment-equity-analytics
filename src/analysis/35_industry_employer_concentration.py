import pandas as pd

df = pd.read_csv("data/processed/employment_equity_merged.csv")

df = df[df["submission_year"] == 2024].copy()

employer_totals = (
    df.groupby(["industry_sector", "ee_ref"])
    .agg(
        employer_workforce=("total_employees", "sum")
    )
    .reset_index()
)

industry_totals = (
    employer_totals.groupby("industry_sector")
    .agg(
        industry_workforce=("employer_workforce", "sum"),
        employer_count=("ee_ref", "nunique")
    )
    .reset_index()
)

largest = (
    employer_totals
    .sort_values("employer_workforce", ascending=False)
    .drop_duplicates("industry_sector")
    .rename(columns={
        "ee_ref": "largest_employer",
        "employer_workforce": "largest_employer_workforce"
    })
)

results = industry_totals.merge(
    largest,
    on="industry_sector"
)

results["largest_employer_share"] = (
    results["largest_employer_workforce"]
    / results["industry_workforce"] * 100
)

results["remaining_workforce"] = (
    results["industry_workforce"]
    - results["largest_employer_workforce"]
)

results["remaining_employers"] = (
    results["employer_count"] - 1
)

results = results.sort_values(
    "largest_employer_share",
    ascending=False
)

print("\nINDUSTRY EMPLOYER CONCENTRATION: 2024")
print("=" * 110)

print(
    results[
        [
            "industry_sector",
            "employer_count",
            "industry_workforce",
            "largest_employer_workforce",
            "largest_employer_share",
            "remaining_workforce",
            "remaining_employers"
        ]
    ].round(2).to_string(index=False)
)

print("\nAnalysis complete.")
