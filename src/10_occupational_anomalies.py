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

target = "aa49efde7c5a2d453c9ad70aaf824b8b"

categories = [
    "Top management",
    "Temporary employees",
    "Temporary",
    "Professionally qualified and experienced specialists and mid-management"
]

print("\n" + "=" * 75)
print("1. TOTAL WORKFORCE BY OCCUPATIONAL CATEGORY AND YEAR")
print("=" * 75)

summary = (
    df.groupby(["submission_year", "occupation_level"])
    ["total_employees"]
    .sum()
    .unstack(fill_value=0)
)

print(summary[categories].to_string())


print("\n" + "=" * 75)
print("2. LARGEST EMPLOYER SHARE BY CATEGORY")
print("=" * 75)

employer_category = (
    df.groupby(["submission_year", "occupation_level", "ee_ref"])
    ["total_employees"]
    .sum()
    .reset_index()
)

target_category = employer_category[
    employer_category["ee_ref"] == target
]

for category in categories:

    print(f"\n{category}")

    yearly_category = (
        employer_category[
            employer_category["occupation_level"] == category
        ]
        .groupby("submission_year")["total_employees"]
        .sum()
    )

    target_values = (
        target_category[
            target_category["occupation_level"] == category
        ]
        .set_index("submission_year")["total_employees"]
    )

    result = pd.DataFrame({
        "category_total": yearly_category,
        "target_employer": target_values
    }).fillna(0)

    result["employer_share_pct"] = (
        result["target_employer"]
        / result["category_total"].replace(0, pd.NA)
        * 100
    )

    print(result.round(2).to_string())


print("\n" + "=" * 75)
print("3. TOP FIVE EMPLOYERS IN 2022 TOP MANAGEMENT")
print("=" * 75)

top_management_2022 = (
    df[
        (df["submission_year"] == 2022)
        & (df["occupation_level"] == "Top management")
    ]
    .nlargest(5, "total_employees")
)

print(
    top_management_2022[
        ["ee_ref", "total_employees"]
    ].to_string(index=False)
)


print("\nINVESTIGATION COMPLETE")
