import pandas as pd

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

TARGET_OCCUPATION = (
    "Professionally qualified and experienced specialists "
    "and mid-management"
)

df = df[
    df["occupation_level"] == TARGET_OCCUPATION
].copy()

df["female_total"] = df[female_columns].sum(axis=1)
df["male_total"] = df[male_columns].sum(axis=1)

df["total_workforce"] = (
    df["female_total"] + df["male_total"]
)

df["female_percentage"] = (
    df["female_total"] / df["total_workforce"] * 100
)

# Compare employer-level data in 2018 and 2019
comparison = df[
    df["submission_year"].isin([2018, 2019])
].pivot(
    index="ee_ref",
    columns="submission_year",
    values="female_percentage"
)

comparison.columns = ["female_2018", "female_2019"]

comparison["change_pp"] = (
    comparison["female_2019"] - comparison["female_2018"]
)

comparison = comparison.dropna(
    subset=["female_2018", "female_2019"]
)

print("\n" + "=" * 85)
print("EMPLOYER-LEVEL CHANGE: 2018 TO 2019")
print("=" * 85)

print(f"Employers compared: {len(comparison)}")
print(
    f"Employers with increased female representation: "
    f"{(comparison['change_pp'] > 0).sum()}"
)
print(
    f"Employers with decreased female representation: "
    f"{(comparison['change_pp'] < 0).sum()}"
)
print(
    f"Employers with unchanged representation: "
    f"{(comparison['change_pp'] == 0).sum()}"
)

print("\nChange distribution (percentage points):")
print(comparison["change_pp"].describe().round(2))

print("\nLargest positive changes:")
print(
    comparison.nlargest(10, "change_pp")[
        ["female_2018", "female_2019", "change_pp"]
    ].round(2).to_string()
)

print("\nLargest negative changes:")
print(
    comparison.nsmallest(10, "change_pp")[
        ["female_2018", "female_2019", "change_pp"]
    ].round(2).to_string()
)

print("\nAnalysis complete.")
