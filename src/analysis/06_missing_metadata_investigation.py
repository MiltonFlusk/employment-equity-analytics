import pandas as pd
from pathlib import Path

DATA_DIR = Path("data/raw")

df = pd.read_csv(DATA_DIR / "ee_meta.csv")

print("\n" + "=" * 70)
print("1. EMPLOYERS WITH NO NAME IN ANY YEAR")
print("=" * 70)

name_columns = [
    f"dti_registration_name_{year}"
    for year in range(2013, 2025)
]

name_missing = df[name_columns].isna().all(axis=1)

no_name = df.loc[
    name_missing,
    ["ee_ref", "business_type_2024",
     "province_physical_2024", "city_town_physical_2024"]
]

print(no_name.to_string(index=False))


print("\n" + "=" * 70)
print("2. MISSING INDUSTRY CLASSIFICATIONS IN 2022")
print("=" * 70)

missing_industry = df[
    df["industry_sector_2022"].isna()
]

print(
    missing_industry[
        [
            "ee_ref",
            "dti_registration_name_2021",
            "dti_registration_name_2022",
            "industry_sector_2021",
            "industry_sector_2022",
            "industry_sector_2023"
        ]
    ].to_string(index=False)
)


print("\n" + "=" * 70)
print("3. MISSING SETA CLASSIFICATIONS IN 2013")
print("=" * 70)

missing_seta = df[
    df["seta_classification_2013"].isna()
]

print(
    missing_seta[
        [
            "ee_ref",
            "dti_registration_name_2013",
            "seta_classification_2013",
            "seta_classification_2014"
        ]
    ].to_string(index=False)
)


print("\n" + "=" * 70)
print("INVESTIGATION COMPLETE")
print("=" * 70)
