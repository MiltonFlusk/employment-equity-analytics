import pandas as pd

df = pd.read_csv("data/processed/employment_equity_merged.csv")

df = df[df["submission_year"] == 2024].copy()

selected_industries = [
    "MANUFACTURING",
    "FINANCIAL AND INSURANCE ACTIVITIES",
    "CONSTRUCTION",
]

df = df[df["industry_sector"].isin(selected_industries)].copy()

groups = {
    "African": ["african_female", "african_male"],
    "Coloured": ["coloured_female", "coloured_male"],
    "Indian": ["indian_female", "indian_male"],
    "White": ["white_female", "white_male"],
    "Foreign": ["foreign_female", "foreign_male"],
}

for group, columns in groups.items():
    df[f"{group.lower()}_employees"] = df[columns].sum(axis=1)

group_columns = [
    f"{group.lower()}_employees"
    for group in groups
]

analysis = (
    df.groupby(
        ["industry_sector", "occupation_level"],
        dropna=False
    )
    .agg(
        total_employees=("total_employees", "sum"),
        employer_count=("ee_ref", "nunique"),
        **{
            column: (column, "sum")
            for column in group_columns
        }
    )
    .reset_index()
)

for group in groups:
    column = f"{group.lower()}_employees"

    analysis[f"{group.lower()}_representation"] = (
        analysis[column] / analysis["total_employees"]
    ) * 100

representation_columns = [
    f"{group.lower()}_representation"
    for group in groups
]

for industry in selected_industries:
    industry_data = analysis[
        analysis["industry_sector"] == industry
    ]

    print("\n" + "=" * 110)
    print(f"INDUSTRY: {industry}")
    print("=" * 110)

    print(
        industry_data[
            [
                "occupation_level",
                "employer_count",
                "total_employees",
            ] + representation_columns
        ].round(2).to_string(index=False)
    )

print("\nAnalysis complete.")
