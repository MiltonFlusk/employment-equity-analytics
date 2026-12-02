import pandas as pd
from pathlib import Path

# --------------------------------------------------
# 1. Load data
# --------------------------------------------------

df = pd.read_csv(
    "data/processed/employment_equity_merged.csv",
    dtype={"ee_ref": str}
)

TARGET = "aa49efde7c5a2d453c9ad70aaf824b8b"

# --------------------------------------------------
# 2. Aggregate workforce by employer and year
# --------------------------------------------------

employer_year = (
    df.groupby(["submission_year", "ee_ref"])["total_employees"]
    .sum()
    .reset_index()
)

# --------------------------------------------------
# 3. Calculate annual totals with all employers
# --------------------------------------------------

all_employers = (
    employer_year.groupby("submission_year")["total_employees"]
    .sum()
    .rename("all_employers")
)

# --------------------------------------------------
# 4. Calculate annual totals excluding target
# --------------------------------------------------

without_target = (
    employer_year[
        employer_year["ee_ref"] != TARGET
    ]
    .groupby("submission_year")["total_employees"]
    .sum()
    .rename("excluding_largest_employer")
)

# --------------------------------------------------
# 5. Combine results
# --------------------------------------------------

comparison = pd.concat(
    [all_employers, without_target],
    axis=1
)

comparison["largest_employer_contribution"] = (
    comparison["all_employers"]
    - comparison["excluding_largest_employer"]
)

comparison["largest_employer_share_pct"] = (
    comparison["largest_employer_contribution"]
    / comparison["all_employers"]
    * 100
)

comparison["change_all_pct"] = (
    comparison["all_employers"].pct_change() * 100
)

comparison["change_excluding_pct"] = (
    comparison["excluding_largest_employer"].pct_change() * 100
)

# --------------------------------------------------
# 6. Display results
# --------------------------------------------------

print("\n" + "=" * 85)
print("SENSITIVITY ANALYSIS: LARGEST EMPLOYER")
print("=" * 85)

print(comparison.round(2).to_string())

# --------------------------------------------------
# 7. Compare overall changes
# --------------------------------------------------

first = comparison.iloc[0]
last = comparison.iloc[-1]

change_all = (
    (last["all_employers"] / first["all_employers"]) - 1
) * 100

change_excluding = (
    (
        last["excluding_largest_employer"]
        / first["excluding_largest_employer"]
    ) - 1
) * 100

print("\n" + "=" * 85)
print("2013–2024 COMPARISON")
print("=" * 85)

print("Change including largest employer:", round(change_all, 2), "%")
print("Change excluding largest employer:", round(change_excluding, 2), "%")

print("\nAnalysis complete.")
