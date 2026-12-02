import pandas as pd

df = pd.read_csv(
    "data/processed/summaries/employer_year_workforce.csv"
)

print("\nEMPLOYER REPORTING VALIDATION")
print("=" * 70)

# 1. Reporting coverage
coverage = (
    df.groupby("ee_ref")
    .agg(
        reporting_years=("submission_year", "nunique"),
        first_year=("submission_year", "min"),
        last_year=("submission_year", "max")
    )
    .reset_index()
)

print("\n1. REPORTING HISTORY")
print("-" * 70)

print("Employers:", len(coverage))
print("Employers reporting all 12 years:",
      (coverage["reporting_years"] == 12).sum())
print("Employers reporting fewer than 12 years:",
      (coverage["reporting_years"] < 12).sum())

print("\nReporting-year distribution:")
print(coverage["reporting_years"].value_counts().sort_index())

# 2. Missing employer names
print("\n2. MISSING EMPLOYER NAMES")
print("-" * 70)

missing_names = df[df["employer_name"].isna()]["ee_ref"].nunique()

print("Employers with missing names:", missing_names)

# 3. First and last year verification
print("\n3. FIRST AND LAST REPORTING YEARS")
print("-" * 70)

print("Earliest year:", df["submission_year"].min())
print("Latest year:", df["submission_year"].max())

# 4. Check reporting gaps
print("\n4. REPORTING GAPS")
print("-" * 70)

expected_years = set(range(2013, 2025))

coverage["missing_years"] = coverage["ee_ref"].apply(
    lambda ref: sorted(
        expected_years -
        set(df.loc[df["ee_ref"] == ref, "submission_year"])
    )
)

gaps = coverage[coverage["missing_years"].apply(len) > 0]

print("Employers with gaps:", len(gaps))

print("\nExamples:")
print(
    gaps[
        ["ee_ref", "reporting_years", "missing_years"]
    ].head(10).to_string(index=False)
)

print("\nVALIDATION COMPLETE")
