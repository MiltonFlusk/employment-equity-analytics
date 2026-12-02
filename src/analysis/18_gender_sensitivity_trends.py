import pandas as pd

df = pd.read_csv(
    "data/processed/employment_equity_merged.csv",
    dtype={"ee_ref": str}
)

TARGET = "aa49efde7c5a2d453c9ad70aaf824b8b"

female_columns = [
    "african_female",
    "coloured_female",
    "indian_female",
    "white_female",
    "foreign_female"
]

male_columns = [
    "african_male",
    "coloured_male",
    "indian_male",
    "white_male",
    "foreign_male"
]

datasets = {
    "All employers": df,
    "Excluding largest": df[df["ee_ref"] != TARGET]
}

results = []

for name, data in datasets.items():

    annual = data.groupby("submission_year")[
        female_columns + male_columns
    ].sum()

    annual["female_total"] = annual[female_columns].sum(axis=1)
    annual["male_total"] = annual[male_columns].sum(axis=1)

    annual["total_workforce"] = (
        annual["female_total"] + annual["male_total"]
    )

    annual["female_percentage"] = (
        annual["female_total"] / annual["total_workforce"] * 100
    )

    annual["male_percentage"] = (
        annual["male_total"] / annual["total_workforce"] * 100
    )

    for year, row in annual.iterrows():

        results.append({
            "year": year,
            "dataset": name,
            "female_percentage": row["female_percentage"],
            "male_percentage": row["male_percentage"],
            "female_total": row["female_total"],
            "male_total": row["male_total"]
        })

comparison = pd.DataFrame(results)

female_comparison = comparison.pivot(
    index="year",
    columns="dataset",
    values="female_percentage"
)

female_comparison["difference_pp"] = (
    female_comparison["All employers"]
    - female_comparison["Excluding largest"]
)

print("\n" + "=" * 85)
print("ANNUAL FEMALE REPRESENTATION: SENSITIVITY ANALYSIS")
print("=" * 85)

print(female_comparison.round(2).to_string())

print("\n" + "=" * 85)
print("ANNUAL GENDER REPRESENTATION: ALL EMPLOYERS")
print("=" * 85)

print(
    comparison[comparison["dataset"] == "All employers"][
        ["year", "female_percentage", "male_percentage"]
    ].round(2).to_string(index=False)
)

print("\n" + "=" * 85)
print("ANNUAL GENDER REPRESENTATION: EXCLUDING LARGEST EMPLOYER")
print("=" * 85)

print(
    comparison[comparison["dataset"] == "Excluding largest"][
        ["year", "female_percentage", "male_percentage"]
    ].round(2).to_string(index=False)
)

print("\nAnalysis complete.")
