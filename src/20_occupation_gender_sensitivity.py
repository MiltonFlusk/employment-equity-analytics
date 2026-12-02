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

# Focus on 2024
df = df[df["submission_year"] == 2024].copy()

# Create employer groups
datasets = {
    "All employers": df,
    "Excluding largest": df[df["ee_ref"] != TARGET]
}

results = []

for dataset_name, data in datasets.items():

    grouped = data.groupby("occupation_level")[
        female_columns + male_columns
    ].sum()

    grouped["female_total"] = grouped[female_columns].sum(axis=1)

    grouped["male_total"] = grouped[male_columns].sum(axis=1)

    grouped["total_workforce"] = (
        grouped["female_total"] + grouped["male_total"]
    )

    grouped["female_percentage"] = (
        grouped["female_total"]
        / grouped["total_workforce"] * 100
    )

    for occupation, row in grouped.iterrows():

        results.append({
            "occupation_level": occupation,
            "dataset": dataset_name,
            "female_percentage": row["female_percentage"],
            "male_percentage": (
                row["male_total"] / row["total_workforce"] * 100
            ),
            "workforce": row["total_workforce"]
        })

results_df = pd.DataFrame(results)

comparison = results_df.pivot(
    index="occupation_level",
    columns="dataset",
    values="female_percentage"
)

comparison["difference_pp"] = (
    comparison["All employers"]
    - comparison["Excluding largest"]
)

print("\n" + "=" * 110)
print("2024 FEMALE REPRESENTATION BY OCCUPATIONAL LEVEL")
print("=" * 110)

print(comparison.round(2).to_string())

print("\n" + "=" * 110)
print("2024 WORKFORCE COUNTS BY OCCUPATIONAL LEVEL")
print("=" * 110)

print(
    results_df.pivot(
        index="occupation_level",
        columns="dataset",
        values="workforce"
    ).round(0).to_string()
)

print("\nAnalysis complete.")
