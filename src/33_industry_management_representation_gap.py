import pandas as pd

df = pd.read_csv("data/processed/employment_equity_merged.csv")
df = df[df["submission_year"] == 2024].copy()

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
    df.groupby(["industry_sector", "occupation_level"])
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
        analysis[column] / analysis["total_employees"] * 100
    )

professional = (
    "Professionally qualified and experienced specialists "
    "and mid-management"
)
top_management = "Top management"

selected = analysis[
    analysis["occupation_level"].isin(
        [professional, top_management]
    )
].copy()

representation_columns = [
    f"{group.lower()}_representation"
    for group in groups
]

wide = selected.pivot(
    index="industry_sector",
    columns="occupation_level",
    values=representation_columns,
)

wide.columns = [
    f"{group}_{level}"
    for group, level in wide.columns
]

wide = wide.reset_index()

for group in groups:
    group_name = group.lower()

    wide[f"{group_name}_gap"] = (
        wide[f"{group_name}_representation_{top_management}"]
        - wide[f"{group_name}_representation_{professional}"]
    )

print("\n" + "=" * 120)
print("INDUSTRY MANAGEMENT REPRESENTATION GAPS: 2024")
print("=" * 120)

for group in groups:
    column = f"{group.lower()}_gap"

    print(f"\n{group.upper()}: TOP MANAGEMENT MINUS PROFESSIONAL")
    print("-" * 90)

    print(
        wide[["industry_sector", column]]
        .sort_values(column)
        .round(2)
        .to_string(index=False)
    )

print("\nAnalysis complete.")
