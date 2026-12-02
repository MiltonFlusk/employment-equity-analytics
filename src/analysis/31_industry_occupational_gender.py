import pandas as pd

df = pd.read_csv("data/processed/employment_equity_merged.csv")

df = df[df["submission_year"] == 2024].copy()

female_columns = [
    "african_female",
    "coloured_female",
    "indian_female",
    "white_female",
    "foreign_female",
]

df["female_employees"] = df[female_columns].sum(axis=1)

# Aggregate by industry and occupational level
analysis = (
    df.groupby(
        ["industry_sector", "occupation_level"],
        dropna=False
    )
    .agg(
        total_employees=("total_employees", "sum"),
        female_employees=("female_employees", "sum"),
        employer_count=("ee_ref", "nunique"),
    )
    .reset_index()
)

analysis["female_representation"] = (
    analysis["female_employees"]
    / analysis["total_employees"]
) * 100

# Display results for each industry and occupational level
analysis = analysis.sort_values(
    ["industry_sector", "occupation_level"]
)

print("\n" + "=" * 115)
print("FEMALE REPRESENTATION BY INDUSTRY AND OCCUPATIONAL LEVEL: 2024")
print("=" * 115)

print(f"\nIndustries: {analysis['industry_sector'].nunique()}")
print(f"Occupational categories: {analysis['occupation_level'].nunique()}")
print(f"Industry-occupation combinations: {len(analysis)}")

print("\n" + "-" * 115)
print("DETAILED RESULTS")
print("-" * 115)

print(
    analysis[
        [
            "industry_sector",
            "occupation_level",
            "employer_count",
            "total_employees",
            "female_employees",
            "female_representation",
        ]
    ].round(2).to_string(index=False)
)

# Identify lowest female representation in top management
top_management = analysis[
    analysis["occupation_level"] == "Top management"
].sort_values("female_representation")

print("\n" + "-" * 115)
print("FEMALE REPRESENTATION IN TOP MANAGEMENT BY INDUSTRY")
print("-" * 115)

print(
    top_management[
        [
            "industry_sector",
            "employer_count",
            "total_employees",
            "female_representation",
        ]
    ].round(2).to_string(index=False)
)

print("\nAnalysis complete.")
