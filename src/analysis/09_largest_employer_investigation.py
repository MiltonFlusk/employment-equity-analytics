import pandas as pd
from pathlib import Path

DATA_DIR = Path("data/raw")

TARGET = "aa49efde7c5a2d453c9ad70aaf824b8b"

meta = pd.read_csv(DATA_DIR / "ee_meta.csv")
profile = pd.read_csv(DATA_DIR / "ee_profile_all.csv")

demographic_columns = [
    col for col in profile.columns
    if col not in [
        "submission_year",
        "ee_ref",
        "occupation_level"
    ]
]

profile["total_employees"] = (
    profile[demographic_columns].sum(axis=1)
)

print("\n" + "=" * 75)
print("1. EMPLOYER IDENTITY AND METADATA")
print("=" * 75)

employer = meta.loc[meta["ee_ref"] == TARGET]

if employer.empty:
    print("Employer not found in metadata.")
else:
    for year in range(2013, 2025):

        print(f"\n{year}")

        for attribute in [
            "dti_registration_name",
            "industry_sector",
            "business_type",
            "province_physical",
            "city_town_physical"
        ]:

            column = f"{attribute}_{year}"
            value = employer.iloc[0][column]

            print(f"{attribute}: {value}")


print("\n" + "=" * 75)
print("2. WORKFORCE BY OCCUPATIONAL CATEGORY")
print("=" * 75)

target_profile = profile[
    profile["ee_ref"] == TARGET
]

occupation_summary = (
    target_profile.pivot(
        index="submission_year",
        columns="occupation_level",
        values="total_employees"
    )
    .fillna(0)
)

print(occupation_summary.to_string())


print("\n" + "=" * 75)
print("3. TOTAL WORKFORCE BY YEAR")
print("=" * 75)

yearly_totals = (
    target_profile.groupby("submission_year")
    ["total_employees"]
    .sum()
)

print(yearly_totals.to_string())


print("\n" + "=" * 75)
print("4. LARGEST OCCUPATIONAL CATEGORY BY YEAR")
print("=" * 75)

largest_category = (
    target_profile.loc[
        target_profile.groupby("submission_year")
        ["total_employees"].idxmax()
    ][
        [
            "submission_year",
            "occupation_level",
            "total_employees"
        ]
    ]
    .sort_values("submission_year")
)

print(largest_category.to_string(index=False))


print("\nINVESTIGATION COMPLETE")
