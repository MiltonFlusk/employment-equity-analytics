import pandas as pd
from pathlib import Path

DATA_DIR = Path("data/raw")

meta = pd.read_csv(DATA_DIR / "ee_meta.csv")
profile = pd.read_csv(DATA_DIR / "ee_profile_all.csv")

print("\n" + "=" * 70)
print("1. EMPLOYER IDENTIFIER CHECK")
print("=" * 70)

print(f"Metadata records: {len(meta):,}")
print(f"Unique employer references: {meta['ee_ref'].nunique():,}")
print(f"Repeated employer references: {meta['ee_ref'].duplicated().sum():,}")

print("\n" + "=" * 70)
print("2. PROFILE EMPLOYER REFERENCES")
print("=" * 70)

meta_refs = set(meta["ee_ref"].dropna())
profile_refs = set(profile["ee_ref"].dropna())

print(f"Unique profile employer references: {len(profile_refs):,}")
print(f"References found in both datasets: {len(meta_refs & profile_refs):,}")
print(f"Profile references missing from metadata: {len(profile_refs - meta_refs):,}")
print(f"Metadata references absent from profile: {len(meta_refs - profile_refs):,}")

print("\n" + "=" * 70)
print("3. SUBMISSION YEAR DISTRIBUTION")
print("=" * 70)

print(profile["submission_year"].value_counts().sort_index().to_string())

print("\n" + "=" * 70)
print("4. DUPLICATE BUSINESS KEYS")
print("=" * 70)

business_key = ["ee_ref", "submission_year", "occupation_level"]

duplicate_keys = profile.duplicated(
    subset=business_key,
    keep=False
)

print(f"Repeated employer/year/occupation combinations: {duplicate_keys.sum():,}")

if duplicate_keys.any():
    print("\nExamples:")
    print(
        profile.loc[duplicate_keys, business_key]
        .sort_values(business_key)
        .head(10)
        .to_string(index=False)
    )

print("\n" + "=" * 70)
print("5. WORKFORCE COUNT VALIDATION")
print("=" * 70)

demographic_columns = [
    col for col in profile.columns
    if col not in business_key
]

negative_counts = profile[demographic_columns].lt(0)

print(f"Negative workforce values: {negative_counts.sum().sum():,}")

all_zero = profile[demographic_columns].eq(0).all(axis=1)

print(f"Records with all demographic counts equal to zero: {all_zero.sum():,}")

profile["total_employees"] = profile[demographic_columns].sum(axis=1)

print(f"Total employees across all records: {profile['total_employees'].sum():,}")

print("\n" + "=" * 70)
print("6. OCCUPATIONAL LEVELS")
print("=" * 70)

print(profile["occupation_level"].value_counts(dropna=False).to_string())

print("\n" + "=" * 70)
print("DIAGNOSTIC CHECKS COMPLETE")
print("=" * 70)
