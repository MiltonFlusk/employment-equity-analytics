import pandas as pd

# Load merged dataset
df = pd.read_csv("data/processed/employment_equity_merged.csv")

# Analyse 2024 only
df = df[df["submission_year"] == 2024].copy()

# Population-group demographic columns
population_groups = {
    "African": ["african_female", "african_male"],
    "Coloured": ["coloured_female", "coloured_male"],
    "Indian": ["indian_female", "indian_male"],
    "White": ["white_female", "white_male"],
    "Foreign": ["foreign_female", "foreign_male"],
}

# Calculate population-group totals
for group, columns in population_groups.items():
    df[f"{group.lower()}_employees"] = df[columns].sum(axis=1)

group_columns = [
    f"{group.lower()}_employees"
    for group in population_groups
]

# Aggregate workforce by industry
industry = (
    df.groupby("industry_sector", dropna=False)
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

# Calculate representation percentages
for group in population_groups:
    column = f"{group.lower()}_employees"

    industry[f"{group.lower()}_representation"] = (
        industry[column] / industry["total_employees"]
    ) * 100

# Calculate workforce share
industry["workforce_share"] = (
    industry["total_employees"]
    / industry["total_employees"].sum()
) * 100

industry = industry.sort_values(
    "total_employees",
    ascending=False
)

representation_columns = [
    "african_representation",
    "coloured_representation",
    "indian_representation",
    "white_representation",
    "foreign_representation",
]

print("\n" + "=" * 120)
print("POPULATION-GROUP REPRESENTATION BY INDUSTRY: 2024")
print("=" * 120)

print(f"\nIndustries: {len(industry)}")
print(f"Employers: {df['ee_ref'].nunique()}")
print(f"Total workforce: {df['total_employees'].sum():,.0f}")

print("\n" + "-" * 120)
print("INDUSTRY DEMOGRAPHIC COMPOSITION")
print("-" * 120)

print(
    industry[
        [
            "industry_sector",
            "employer_count",
            "total_employees",
            "workforce_share",
        ] + representation_columns
    ].round(2).to_string(index=False)
)

# Identify highest and lowest representation
for group in population_groups:
    column = f"{group.lower()}_representation"

    print("\n" + "-" * 100)
    print(f"{group.upper()} REPRESENTATION: HIGHEST FIVE INDUSTRIES")
    print("-" * 100)

    print(
        industry.nlargest(5, column)[
            [
                "industry_sector",
                "employer_count",
                "total_employees",
                column,
            ]
        ].round(2).to_string(index=False)
    )

    print("\n" + "-" * 100)
    print(f"{group.upper()} REPRESENTATION: LOWEST FIVE INDUSTRIES")
    print("-" * 100)

    print(
        industry.nsmallest(5, column)[
            [
                "industry_sector",
                "employer_count",
                "total_employees",
                column,
            ]
        ].round(2).to_string(index=False)
    )

print("\nAnalysis complete.")
