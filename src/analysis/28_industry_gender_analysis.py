import pandas as pd

# Load merged dataset
df = pd.read_csv("data/processed/employment_equity_merged.csv")

# Select the latest reporting year
df = df[df["submission_year"] == 2024].copy()

# Define demographic columns
female_columns = [
    "african_female",
    "coloured_female",
    "indian_female",
    "white_female",
    "foreign_female",
]

male_columns = [
    "african_male",
    "coloured_male",
    "indian_male",
    "white_male",
    "foreign_male",
]

# Calculate gender totals
df["female_employees"] = df[female_columns].sum(axis=1)
df["male_employees"] = df[male_columns].sum(axis=1)

# Aggregate by industry
industry = (
    df.groupby("industry_sector", dropna=False)
    .agg(
        total_employees=("total_employees", "sum"),
        female_employees=("female_employees", "sum"),
        male_employees=("male_employees", "sum"),
        employer_count=("ee_ref", "nunique"),
    )
    .reset_index()
)

# Calculate representation
industry["female_representation"] = (
    industry["female_employees"]
    / industry["total_employees"]
) * 100

industry["male_representation"] = (
    industry["male_employees"]
    / industry["total_employees"]
) * 100

# Calculate industry share of the total workforce
industry["workforce_share"] = (
    industry["total_employees"]
    / industry["total_employees"].sum()
) * 100

# Sort by workforce size
industry = industry.sort_values(
    "total_employees",
    ascending=False,
)

print("\n" + "=" * 110)
print("INDUSTRY-LEVEL GENDER ANALYSIS: 2024")
print("=" * 110)

print(f"\nIndustries identified: {len(industry)}")
print(f"Employers represented: {df['ee_ref'].nunique()}")
print(f"Total workforce: {df['total_employees'].sum():,.0f}")

print("\n" + "-" * 110)
print("INDUSTRY WORKFORCE AND GENDER REPRESENTATION")
print("-" * 110)

print(
    industry[
        [
            "industry_sector",
            "employer_count",
            "total_employees",
            "workforce_share",
            "female_employees",
            "female_representation",
            "male_representation",
        ]
    ].round(2).to_string(index=False)
)

print("\n" + "-" * 110)
print("FIVE INDUSTRIES WITH HIGHEST FEMALE REPRESENTATION")
print("-" * 110)

print(
    industry.nlargest(5, "female_representation")[
        [
            "industry_sector",
            "employer_count",
            "total_employees",
            "female_representation",
        ]
    ].round(2).to_string(index=False)
)

print("\n" + "-" * 110)
print("FIVE INDUSTRIES WITH LOWEST FEMALE REPRESENTATION")
print("-" * 110)

print(
    industry.nsmallest(5, "female_representation")[
        [
            "industry_sector",
            "employer_count",
            "total_employees",
            "female_representation",
        ]
    ].round(2).to_string(index=False)
)

print("\nAnalysis complete.")
