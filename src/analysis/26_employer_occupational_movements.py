import pandas as pd

df = pd.read_csv("data/processed/workforce_long.csv")

professional = (
    "Professionally qualified and experienced specialists "
    "and mid-management"
)

skilled = (
    "Skilled technical and academically qualified workers, "
    "junior management, supervisors, foremen, and superintendents"
)

df = df[
    (df["submission_year"].isin([2018, 2019]))
    & (df["occupation_level"].isin([professional, skilled]))
].copy()

# Aggregate workforce by employer, year and occupation
summary = (
    df.groupby(["ee_ref", "submission_year", "occupation_level"])
    ["total_employees"]
    .sum()
    .unstack(["occupation_level", "submission_year"])
    .fillna(0)
)

summary.columns = [
    f"{category}_{year}" for category, year in summary.columns
]

summary = summary.reset_index()

# Calculate changes
summary["professional_change"] = (
    summary[f"{professional}_2019"]
    - summary[f"{professional}_2018"]
)

summary["skilled_change"] = (
    summary[f"{skilled}_2019"]
    - summary[f"{skilled}_2018"]
)

summary["combined_change"] = (
    summary["professional_change"]
    + summary["skilled_change"]
)

# Identify employers with opposite movements
summary["opposite_movement"] = (
    (summary["professional_change"] > 0)
    & (summary["skilled_change"] < 0)
)

summary["same_direction"] = (
    ((summary["professional_change"] > 0)
     & (summary["skilled_change"] > 0))
    |
    ((summary["professional_change"] < 0)
     & (summary["skilled_change"] < 0))
)

print("\n" + "=" * 95)
print("EMPLOYER OCCUPATIONAL MOVEMENTS: 2018 TO 2019")
print("=" * 95)

print(f"\nEmployers analysed: {len(summary)}")

print(
    "\nEmployers with professional growth and skilled technical decline:",
    summary["opposite_movement"].sum()
)

print(
    "Employers with both categories moving in the same direction:",
    summary["same_direction"].sum()
)

print(
    "Employers with no opposite movement:",
    (~summary["opposite_movement"]).sum()
)

print("\n" + "-" * 95)
print("LARGEST PROFESSIONAL WORKFORCE INCREASES")
print("-" * 95)

print(
    summary.nlargest(10, "professional_change")[
        [
            "ee_ref",
            "professional_change",
            "skilled_change",
            "combined_change",
            "opposite_movement",
        ]
    ].to_string(index=False)
)

print("\n" + "-" * 95)
print("EMPLOYERS WITH LARGEST SKILLED TECHNICAL DECLINES")
print("-" * 95)

print(
    summary.nsmallest(10, "skilled_change")[
        [
            "ee_ref",
            "professional_change",
            "skilled_change",
            "combined_change",
            "opposite_movement",
        ]
    ].to_string(index=False)
)

print("\nAnalysis complete.")
