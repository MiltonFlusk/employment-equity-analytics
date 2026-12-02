import pandas as pd

df = pd.read_csv("data/processed/employment_equity_cleaned.csv")

print("\nCLEANED DATASET VALIDATION")
print("=" * 65)

# 1. Employer-year coverage
groups = df.groupby(["ee_ref", "submission_year"]).size()

print("\n1. EMPLOYER-YEAR RECORDS")
print("-" * 65)
print(f"Employer-year combinations: {len(groups):,}")
print(f"Expected combinations: 6,000")
print(f"Minimum records per group: {groups.min()}")
print(f"Maximum records per group: {groups.max()}")

# 2. Occupational category consistency
print("\n2. OCCUPATIONAL CATEGORIES")
print("-" * 65)

print(df["occupation_level"].value_counts().to_string())

# 3. Duplicate business keys
print("\n3. DUPLICATE BUSINESS KEYS")
print("-" * 65)

duplicates = df.duplicated(
    subset=["ee_ref", "submission_year", "occupation_level"]
).sum()

print(f"Duplicate business keys: {duplicates}")

# 4. Negative demographic values
print("\n4. NEGATIVE DEMOGRAPHIC VALUES")
print("-" * 65)

demographic_columns = [
    "african_female", "african_male",
    "coloured_female", "coloured_male",
    "foreign_female", "foreign_male",
    "indian_female", "indian_male",
    "white_female", "white_male"
]

negative_count = (df[demographic_columns] < 0).sum().sum()

print(f"Negative values: {negative_count}")

# 5. Workforce totals
print("\n5. WORKFORCE TOTAL VALIDATION")
print("-" * 65)

calculated = df[demographic_columns].sum(axis=1)

mismatches = (calculated != df["total_employees"]).sum()

print(f"Workforce total mismatches: {mismatches}")

# 6. Missing metadata
print("\n6. MISSING METADATA")
print("-" * 65)

for column in [
    "employer_name",
    "industry_sector",
    "seta_classification"
]:
    print(f"{column}: {df[column].isna().sum()}")

print("\nVALIDATION COMPLETE")
