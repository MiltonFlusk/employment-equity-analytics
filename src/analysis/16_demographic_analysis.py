import pandas as pd
from pathlib import Path

# --------------------------------------------------
# 1. Load merged dataset
# --------------------------------------------------

DATA_PATH = Path("data/processed/employment_equity_merged.csv")

df = pd.read_csv(
    DATA_PATH,
    dtype={"ee_ref": str}
)

# --------------------------------------------------
# 2. Define demographic categories
# --------------------------------------------------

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
    "foreign_male"
]

# --------------------------------------------------
# 3. Aggregate demographics by year
# --------------------------------------------------

annual_demographics = (
    df.groupby("submission_year")[demographic_columns]
    .sum()
)

# Calculate annual workforce totals

annual_demographics["total_workforce"] = (
    annual_demographics[demographic_columns].sum(axis=1)
)

# --------------------------------------------------
# 4. Calculate demographic percentages
# --------------------------------------------------

percentage_data = (
    annual_demographics[demographic_columns]
    .div(annual_demographics["total_workforce"], axis=0)
    * 100
)

# --------------------------------------------------
# 5. Aggregate by population group
# --------------------------------------------------

population_groups = {
    "African": ["african_female", "african_male"],
    "Coloured": ["coloured_female", "coloured_male"],
    "Indian": ["indian_female", "indian_male"],
    "White": ["white_female", "white_male"],
    "Foreign": ["foreign_female", "foreign_male"]
}

group_totals = pd.DataFrame(index=annual_demographics.index)

for group, columns in population_groups.items():
    group_totals[group] = annual_demographics[columns].sum(axis=1)

group_percentages = (
    group_totals
    .div(annual_demographics["total_workforce"], axis=0)
    * 100
)

# --------------------------------------------------
# 6. Calculate gender totals
# --------------------------------------------------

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

gender_totals = pd.DataFrame(index=annual_demographics.index)

gender_totals["Female"] = annual_demographics[female_columns].sum(axis=1)
gender_totals["Male"] = annual_demographics[male_columns].sum(axis=1)

gender_percentages = (
    gender_totals
    .div(annual_demographics["total_workforce"], axis=0)
    * 100
)

# --------------------------------------------------
# 7. Display annual demographic totals
# --------------------------------------------------

print("\n" + "=" * 85)
print("1. ANNUAL DEMOGRAPHIC WORKFORCE TOTALS")
print("=" * 85)

print(annual_demographics.round(2).to_string())

# --------------------------------------------------
# 8. Display population group percentages
# --------------------------------------------------

print("\n" + "=" * 85)
print("2. POPULATION GROUP REPRESENTATION (%)")
print("=" * 85)

print(group_percentages.round(2).to_string())

# --------------------------------------------------
# 9. Display gender representation
# --------------------------------------------------

print("\n" + "=" * 85)
print("3. GENDER REPRESENTATION (%)")
print("=" * 85)

print(gender_percentages.round(2).to_string())

# --------------------------------------------------
# 10. Compare 2013 and 2024
# --------------------------------------------------

print("\n" + "=" * 85)
print("4. DEMOGRAPHIC COMPOSITION: 2013 VS 2024")
print("=" * 85)

comparison = pd.DataFrame({
    "2013": group_percentages.loc[2013],
    "2024": group_percentages.loc[2024]
})

comparison["change_percentage_points"] = (
    comparison["2024"] - comparison["2013"]
)

print(comparison.round(2).to_string())

print("\nAnalysis complete.")
