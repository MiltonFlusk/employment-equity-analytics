import pandas as pd

# --------------------------------------------------
# 1. Load data
# --------------------------------------------------

df = pd.read_csv(
    "data/processed/employment_equity_merged.csv",
    dtype={"ee_ref": str}
)

TARGET = "aa49efde7c5a2d453c9ad70aaf824b8b"

demographic_columns = [
    "african_female", "african_male",
    "coloured_female", "coloured_male",
    "indian_female", "indian_male",
    "white_female", "white_male",
    "foreign_female", "foreign_male"
]

groups = {
    "African": ["african_female", "african_male"],
    "Coloured": ["coloured_female", "coloured_male"],
    "Indian": ["indian_female", "indian_male"],
    "White": ["white_female", "white_male"],
    "Foreign": ["foreign_female", "foreign_male"]
}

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

# --------------------------------------------------
# 2. Create two datasets
# --------------------------------------------------

datasets = {
    "All employers": df,
    "Excluding largest employer": df[df["ee_ref"] != TARGET]
}

# --------------------------------------------------
# 3. Calculate demographic representation
# --------------------------------------------------

results = {}

for name, data in datasets.items():

    totals = data[demographic_columns].sum()

    total_workforce = totals.sum()

    population_results = {}

    for group, columns in groups.items():

        population_results[group] = (
            totals[columns].sum() / total_workforce * 100
        )

    female_percentage = (
        totals[female_columns].sum() / total_workforce * 100
    )

    male_percentage = (
        totals[male_columns].sum() / total_workforce * 100
    )

    results[name] = {
        **population_results,
        "Female": female_percentage,
        "Male": male_percentage,
        "Total workforce": total_workforce
    }

# --------------------------------------------------
# 4. Display comparison
# --------------------------------------------------

comparison = pd.DataFrame(results)

print("\n" + "=" * 85)
print("DEMOGRAPHIC SENSITIVITY ANALYSIS")
print("=" * 85)

print(comparison.round(2).to_string())

print("\nAnalysis complete.")
