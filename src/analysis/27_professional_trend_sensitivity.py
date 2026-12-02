import pandas as pd

df = pd.read_csv("data/processed/workforce_long.csv")

department = "aa49efde7c5a2d453c9ad70aaf824b8b"

category = (
    "Professionally qualified and experienced specialists "
    "and mid-management"
)

female_columns = [
    "african_female",
    "coloured_female",
    "indian_female",
    "white_female",
    "foreign_female",
]

df = df[
    (df["occupation_level"] == category)
    & (df["submission_year"].isin([2018, 2019]))
].copy()

df["female_employees"] = df[female_columns].sum(axis=1)

def calculate_metrics(data, label):
    result = (
        data.groupby("submission_year")
        .agg(
            total_employees=("total_employees", "sum"),
            female_employees=("female_employees", "sum"),
        )
    )

    result["female_representation"] = (
        result["female_employees"] / result["total_employees"]
    ) * 100

    result["group"] = label

    return result.reset_index()

all_employers = calculate_metrics(df, "All employers")

department_data = df[df["ee_ref"] == department]
department_only = calculate_metrics(
    department_data,
    "KZN Department of Education"
)

other_data = df[df["ee_ref"] != department]
other_employers = calculate_metrics(
    other_data,
    "Remaining 499 employers"
)

results = pd.concat(
    [all_employers, department_only, other_employers],
    ignore_index=True
)

print("\n" + "=" * 90)
print("PROFESSIONAL WORKFORCE: EMPLOYER SENSITIVITY ANALYSIS")
print("=" * 90)

print(
    results[
        [
            "group",
            "submission_year",
            "total_employees",
            "female_employees",
            "female_representation",
        ]
    ].round(2).to_string(index=False)
)

print("\n" + "=" * 90)
print("2018–2019 CHANGES")
print("=" * 90)

for label, group in results.groupby("group"):
    group = group.set_index("submission_year")

    workforce_change = (
        group.loc[2019, "total_employees"]
        - group.loc[2018, "total_employees"]
    )

    female_change = (
        group.loc[2019, "female_employees"]
        - group.loc[2018, "female_employees"]
    )

    representation_change = (
        group.loc[2019, "female_representation"]
        - group.loc[2018, "female_representation"]
    )

    print(f"\n{label}")
    print(f"Workforce change: {workforce_change:+,.0f}")
    print(f"Female employee change: {female_change:+,.0f}")
    print(
        f"Female representation change: "
        f"{representation_change:+.2f} percentage points"
    )

print("\nAnalysis complete.")
