import pandas as pd

# Load data
df = pd.read_csv(
    "data/processed/employment_equity_merged.csv",
    dtype={"ee_ref": str}
)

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

# Aggregate by year and occupational level
occupation_gender = (
    df.groupby(["submission_year", "occupation_level"])[
        female_columns + male_columns
    ]
    .sum()
    .reset_index()
)

occupation_gender["female_total"] = (
    occupation_gender[female_columns].sum(axis=1)
)

occupation_gender["male_total"] = (
    occupation_gender[male_columns].sum(axis=1)
)

occupation_gender["total_workforce"] = (
    occupation_gender["female_total"]
    + occupation_gender["male_total"]
)

occupation_gender["female_percentage"] = (
    occupation_gender["female_total"]
    / occupation_gender["total_workforce"] * 100
)

occupation_gender["male_percentage"] = (
    occupation_gender["male_total"]
    / occupation_gender["total_workforce"] * 100
)

# Compare 2013 and 2024
comparison = occupation_gender[
    occupation_gender["submission_year"].isin([2013, 2024])
].pivot(
    index="occupation_level",
    columns="submission_year",
    values="female_percentage"
)

comparison.columns = ["Female_2013", "Female_2024"]

comparison["Change_pp"] = (
    comparison["Female_2024"] - comparison["Female_2013"]
)

print("\n" + "=" * 100)
print("FEMALE REPRESENTATION BY OCCUPATIONAL LEVEL")
print("=" * 100)

print(comparison.round(2).to_string())

# Display all annual results
print("\n" + "=" * 100)
print("ANNUAL FEMALE REPRESENTATION BY OCCUPATIONAL LEVEL")
print("=" * 100)

print(
    occupation_gender.pivot(
        index="submission_year",
        columns="occupation_level",
        values="female_percentage"
    ).round(2).to_string()
)

print("\nAnalysis complete.")
