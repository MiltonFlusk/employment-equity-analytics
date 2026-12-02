import pandas as pd

df = pd.read_csv("data/processed/employment_equity_merged.csv")

metadata_columns = [
    "employer_name",
    "industry_sector",
    "seta_classification"
]

print("\nMISSING METADATA BY YEAR")
print("=" * 80)

for column in metadata_columns:
    print(f"\n{column.upper()}")
    print("-" * 80)

    result = (
        df.groupby("submission_year")[column]
        .agg(
            total_records="size",
            missing_records=lambda x: x.isna().sum()
        )
    )

    result["missing_percentage"] = (
        result["missing_records"] /
        result["total_records"] * 100
    )

    print(result.round(2).to_string())

print("\nUNIQUE EMPLOYERS AFFECTED")
print("=" * 80)

for column in metadata_columns:
    affected = (
        df.loc[df[column].isna(), "ee_ref"]
        .nunique()
    )

    print(f"{column}: {affected} employers")

print("\nANALYSIS COMPLETE")
