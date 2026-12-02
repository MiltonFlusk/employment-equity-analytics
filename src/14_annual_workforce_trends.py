import pandas as pd
from pathlib import Path

# --------------------------------------------------
# 1. Load merged dataset
# --------------------------------------------------

DATA_PATH = Path("data/processed/employment_equity_merged.csv")

df = pd.read_csv(
    DATA_PATH,
    dtype={"ee_ref": str}
)

# --------------------------------------------------
# 2. Aggregate workforce by employer and year
# --------------------------------------------------

employer_year = (
    df.groupby(
        ["submission_year", "ee_ref"],
        as_index=False
    )["total_employees"]
    .sum()
)

# --------------------------------------------------
# 3. Calculate annual workforce statistics
# --------------------------------------------------

annual = (
    employer_year.groupby("submission_year")
    .agg(
        total_workforce=("total_employees", "sum"),
        employers_reporting=("ee_ref", "nunique"),
        average_workforce=("total_employees", "mean"),
        median_workforce=("total_employees", "median")
    )
)

# --------------------------------------------------
# 4. Calculate year-on-year change
# --------------------------------------------------

annual["workforce_change"] = (
    annual["total_workforce"].diff()
)

annual["workforce_change_pct"] = (
    annual["total_workforce"].pct_change() * 100
)

# --------------------------------------------------
# 5. Display results
# --------------------------------------------------

print("\n" + "=" * 75)
print("ANNUAL WORKFORCE TRENDS: 2013–2024")
print("=" * 75)

print(annual.round(2).to_string())

# --------------------------------------------------
# 6. Overall change
# --------------------------------------------------

first_year = annual.iloc[0]
last_year = annual.iloc[-1]

overall_change = (
    (last_year["total_workforce"] /
     first_year["total_workforce"]) - 1
) * 100

print("\n" + "=" * 75)
print("OVERALL WORKFORCE CHANGE")
print("=" * 75)

print("2013 workforce:", int(first_year["total_workforce"]))
print("2024 workforce:", int(last_year["total_workforce"]))
print("Percentage change:", round(overall_change, 2), "%")

print("\nAnalysis complete.")
