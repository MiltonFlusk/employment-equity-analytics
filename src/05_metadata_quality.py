import pandas as pd
from pathlib import Path

DATA_DIR = Path("data/raw")

df = pd.read_csv(DATA_DIR / "ee_meta.csv")

years = list(range(2013, 2025))

attributes = [
    "dti_registration_name",
    "industry_sector",
    "seta_classification",
    "business_type",
    "province_physical",
    "city_town_physical"
]

print("\n" + "=" * 75)
print("1. METADATA COMPLETENESS BY ATTRIBUTE AND YEAR")
print("=" * 75)

for attribute in attributes:

    print(f"\n{attribute.upper()}")

    for year in years:

        column = f"{attribute}_{year}"

        missing = df[column].isna().sum()
        percentage = missing / len(df) * 100

        print(
            f"{year}: {missing:3} missing "
            f"({percentage:5.2f}%)"
        )


print("\n" + "=" * 75)
print("2. EMPLOYER NAME MISSINGNESS OVER TIME")
print("=" * 75)

name_columns = [
    f"dti_registration_name_{year}"
    for year in years
]

name_missing = df[name_columns].isna()

print("Employers with missing names in each year:")
print(name_missing.sum().to_string())

print(
    "\nEmployers with names missing in every year:",
    name_missing.all(axis=1).sum()
)

print(
    "Employers with at least one missing name:",
    name_missing.any(axis=1).sum()
)

print(
    "Employers with complete names across all years:",
    (~name_missing.any(axis=1)).sum()
)


print("\n" + "=" * 75)
print("3. EMPLOYER NAME COMPLETENESS")
print("=" * 75)

name_completeness = pd.DataFrame({
    "ee_ref": df["ee_ref"],
    "missing_years": name_missing.sum(axis=1),
    "available_years": (~name_missing).sum(axis=1)
})

print(
    name_completeness["available_years"]
    .value_counts()
    .sort_index()
    .to_string()
)


print("\n" + "=" * 75)
print("METADATA QUALITY INVESTIGATION COMPLETE")
print("=" * 75)
