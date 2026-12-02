import pandas as pd

df = pd.read_csv("data/processed/workforce_long.csv")

employer_ref = "aa49efde7c5a2d453c9ad70aaf824b8b"

categories = [
    "Professionally qualified and experienced specialists and mid-management",
    "Skilled technical and academically qualified workers, junior management, supervisors, foremen, and superintendents",
]

demographic_columns = [
    "african_female",
    "african_male",
    "coloured_female",
    "coloured_male",
    "indian_female",
    "indian_male",
    "white_female",
    "white_male",
    "foreign_female",
    "foreign_male",
]

df = df[
    (df["ee_ref"] == employer_ref)
    & (df["occupation_level"].isin(categories))
    & (df["submission_year"].isin([2018, 2019]))
].copy()

summary = (
    df.groupby(["occupation_level", "submission_year"])[demographic_columns]
    .sum()
    .reset_index()
)

comparison = summary.pivot(
    index="occupation_level",
    columns="submission_year",
    values=demographic_columns,
)

comparison.columns = [
    f"{demographic}_{year}"
    for demographic, year in comparison.columns
]

comparison = comparison.reset_index()

print("\n" + "=" * 100)
print("OCCUPATIONAL DEMOGRAPHIC MOVEMENTS: 2018 VS 2019")
print("=" * 100)

for demographic in demographic_columns:
    comparison[f"{demographic}_change"] = (
        comparison[f"{demographic}_2019"]
        - comparison[f"{demographic}_2018"]
    )

    print(f"\n{demographic.upper()}")

    print(
        comparison[
            [
                "occupation_level",
                f"{demographic}_2018",
                f"{demographic}_2019",
                f"{demographic}_change",
            ]
        ].to_string(index=False)
    )

print("\nAnalysis complete.")
