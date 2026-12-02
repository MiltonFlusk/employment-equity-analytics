import pandas as pd

df = pd.read_csv("data/processed/employer_metadata_long.csv")

employer_ref = "aa49efde7c5a2d453c9ad70aaf824b8b"

employer = df[
    (df["ee_ref"] == employer_ref)
    & (df["submission_year"].isin([2017, 2018, 2019, 2020]))
].copy()

columns = [
    "submission_year",
    "employer_name",
    "industry_sector",
    "seta_classification",
    "business_type",
    "province",
    "city",
]

print("\n" + "=" * 90)
print("EMPLOYER METADATA: 2017–2020")
print("=" * 90)

print(employer[columns].sort_values("submission_year").to_string(index=False))

print("\nAnalysis complete.")
