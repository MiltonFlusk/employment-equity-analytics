import pandas as pd
from pathlib import Path

DATA_DIR = Path("data/raw")

df = pd.read_csv(DATA_DIR / "ee_profile_all.csv")

demographic_columns = [
    col for col in df.columns
    if col not in [
        "submission_year",
        "ee_ref",
        "occupation_level"
    ]
]

df["total_employees"] = df[demographic_columns].sum(axis=1)

print("\n" + "=" * 70)
print("1. TOTAL WORKFORCE BY EMPLOYER AND YEAR")
print("=" * 70)

employer_totals = (
    df.groupby(["submission_year", "ee_ref"])
    ["total_employees"]
    .sum()
    .reset_index()
)

print(
    employer_totals["total_employees"]
    .describe(
        percentiles=[0.50, 0.75, 0.90, 0.95, 0.99]
    )
    .to_string()
)


print("\n" + "=" * 70)
print("2. TOP 10 EMPLOYERS BY TOTAL WORKFORCE")
print("=" * 70)

print(
    employer_totals.nlargest(10, "total_employees")
    .to_string(index=False)
)


print("\n" + "=" * 70)
print("3. WORKFORCE CONCENTRATION BY YEAR")
print("=" * 70)

yearly_totals = (
    employer_totals.groupby("submission_year")
    ["total_employees"]
    .sum()
)

largest_employer = (
    employer_totals.loc[
        employer_totals.groupby("submission_year")
        ["total_employees"].idxmax()
    ]
    .set_index("submission_year")
)

concentration = pd.DataFrame({
    "total_workforce": yearly_totals,
    "largest_employer_workforce":
        largest_employer["total_employees"]
})

concentration["largest_employer_share_pct"] = (
    concentration["largest_employer_workforce"]
    / concentration["total_workforce"] * 100
)

print(concentration.round(2).to_string())


print("\n" + "=" * 70)
print("4. LARGEST EMPLOYER OVER TIME")
print("=" * 70)

target = "aa49efde7c5a2d453c9ad70aaf824b8b"

print(
    employer_totals[
        employer_totals["ee_ref"] == target
    ]
    .sort_values("submission_year")
    .to_string(index=False)
)


print("\nINVESTIGATION COMPLETE")
