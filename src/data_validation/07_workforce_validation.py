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

print("\n" + "=" * 70)
print("1. DEMOGRAPHIC COLUMN DATA TYPES")
print("=" * 70)

print(df[demographic_columns].dtypes.to_string())


print("\n" + "=" * 70)
print("2. DESCRIPTIVE STATISTICS")
print("=" * 70)

print(df[demographic_columns].describe().T.to_string())


print("\n" + "=" * 70)
print("3. ZERO AND NON-ZERO VALUES")
print("=" * 70)

for column in demographic_columns:

    zero_count = (df[column] == 0).sum()
    nonzero_count = (df[column] > 0).sum()

    print(
        f"{column:20} "
        f"Zero: {zero_count:6} | "
        f"Non-zero: {nonzero_count:6}"
    )


print("\n" + "=" * 70)
print("4. EXTREME WORKFORCE VALUES")
print("=" * 70)

df["total_employees"] = df[demographic_columns].sum(axis=1)

print(
    df["total_employees"]
    .describe(
        percentiles=[0.50, 0.90, 0.95, 0.99, 0.999]
    )
    .to_string()
)

print("\nLargest 10 employer-occupation records:")

print(
    df.nlargest(10, "total_employees")[
        [
            "submission_year",
            "ee_ref",
            "occupation_level",
            "total_employees"
        ]
    ].to_string(index=False)
)


print("\n" + "=" * 70)
print("5. DEMOGRAPHIC DATA VALIDATION")
print("=" * 70)

print(
    "Negative values:",
    (df[demographic_columns] < 0).sum().sum()
)

print(
    "Missing values:",
    df[demographic_columns].isna().sum().sum()
)

print("\nVALIDATION COMPLETE")
