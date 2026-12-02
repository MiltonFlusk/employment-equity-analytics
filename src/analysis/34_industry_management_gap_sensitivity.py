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

professional = (
    "Professionally qualified and experienced specialists "
    "and mid-management"
)
top_management = "Top management"

# Calculate total workforce per employer within each industry
employer_totals = (
    df.groupby(["industry_sector", "ee_ref"])["total_employees"]
    .sum()
    .reset_index()
)

# Identify the largest employer in each industry
largest_employers = (
    employer_totals
    .sort_values("total_employees", ascending=False)
    .drop_duplicates("industry_sector")
    .rename(columns={
        "ee_ref": "largest_employer",
        "total_employees": "largest_employer_workforce"
    })
)

print("\nLARGEST EMPLOYER IN EACH INDUSTRY")
print("-" * 100)
print(largest_employers.to_string(index=False))

# Attach largest-employer reference to each industry
df = df.merge(
    largest_employers[["industry_sector", "largest_employer"]],
    on="industry_sector",
    how="left"
)

# Calculate representation gaps for a given dataset
def calculate_gaps(data, scenario):

    records = []

    for industry, industry_data in data.groupby("industry_sector"):

        professional_data = industry_data[
            industry_data["occupation_level"] == professional
        ]

        top_data = industry_data[
            industry_data["occupation_level"] == top_management
        ]

        if professional_data.empty or top_data.empty:
            continue

        professional_total = professional_data["total_employees"].sum()
        top_total = top_data["total_employees"].sum()

        record = {
            "industry_sector": industry,
            "scenario": scenario,
            "professional_total": professional_total,
            "top_management_total": top_total,
        }

        for group, columns in groups.items():

            group_name = group.lower()

            professional_count = professional_data[columns].sum().sum()
            top_count = top_data[columns].sum().sum()

            professional_rep = (
                professional_count / professional_total * 100
                if professional_total else 0
            )

            top_rep = (
                top_count / top_total * 100
                if top_total else 0
            )

            record[f"{group_name}_professional"] = professional_rep
            record[f"{group_name}_top"] = top_rep
            record[f"{group_name}_gap"] = top_rep - professional_rep

        records.append(record)

    return pd.DataFrame(records)


# Scenario 1: All employers
all_employers = calculate_gaps(df, "All employers")

# Scenario 2: Exclude the largest employer from each industry
remaining_employers = df[
    df["ee_ref"] != df["largest_employer"]
].copy()

excluding_largest = calculate_gaps(
    remaining_employers,
    "Excluding largest employer"
)

# Combine results
comparison = all_employers.merge(
    excluding_largest,
    on="industry_sector",
    suffixes=("_all", "_excluding")
)

print("\n" + "=" * 120)
print("INDUSTRY MANAGEMENT REPRESENTATION GAP: SENSITIVITY ANALYSIS")
print("=" * 120)

for group in groups:

    column = f"{group.lower()}_gap"

    comparison[f"{group.lower()}_gap_change"] = (
        comparison[f"{column}_excluding"]
        - comparison[f"{column}_all"]
    )

    print(f"\n{group.upper()} REPRESENTATION GAP")
    print("-" * 100)

    output = comparison[
        [
            "industry_sector",
            f"{column}_all",
            f"{column}_excluding",
            f"{group.lower()}_gap_change",
        ]
    ].sort_values(f"{column}_all")

    print(output.round(2).to_string(index=False))

print("\nAnalysis complete.")
