import pandas as pd
from pathlib import Path

# --------------------------------------------------
# 1. File locations
# --------------------------------------------------

RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------
# 2. Load original metadata
# --------------------------------------------------

metadata = pd.read_csv(
    RAW_DIR / "ee_meta.csv",
    dtype={"ee_ref": str}
)

print("Original shape:", metadata.shape)

# --------------------------------------------------
# 3. Reshape metadata from wide to long
# --------------------------------------------------

records = []

for year in range(2013, 2025):

    year_data = pd.DataFrame({
        "ee_ref": metadata["ee_ref"],
        "submission_year": year,
        "employer_name": metadata[f"dti_registration_name_{year}"],
        "industry_sector": metadata[f"industry_sector_{year}"],
        "seta_classification": metadata[f"seta_classification_{year}"],
        "business_type": metadata[f"business_type_{year}"],
        "province": metadata[f"province_physical_{year}"],
        "city": metadata[f"city_town_physical_{year}"]
    })

    records.append(year_data)

employer_metadata = pd.concat(
    records,
    ignore_index=True
)

# --------------------------------------------------
# 4. Standardise text formatting
# --------------------------------------------------

text_columns = [
    "employer_name",
    "industry_sector",
    "seta_classification",
    "business_type",
    "province",
    "city"
]

for column in text_columns:

    employer_metadata[column] = (
        employer_metadata[column]
        .astype("string")
        .str.strip()
        .str.replace(r"\s+", " ", regex=True)
    )

# --------------------------------------------------
# 5. Validate transformation
# --------------------------------------------------

print("\nTRANSFORMED DATA")
print("Shape:", employer_metadata.shape)
print("Unique employers:", employer_metadata["ee_ref"].nunique())
print("Unique years:", employer_metadata["submission_year"].nunique())

print(
    "\nRecords per year:"
)

print(
    employer_metadata.groupby("submission_year").size()
)

print(
    "\nDuplicate employer-year combinations:",
    employer_metadata.duplicated(
        subset=["ee_ref", "submission_year"]
    ).sum()
)

print(
    "\nMissing values:"
)

print(employer_metadata.isna().sum())

# --------------------------------------------------
# 6. Save processed dataset
# --------------------------------------------------

output_path = PROCESSED_DIR / "employer_metadata_long.csv"

employer_metadata.to_csv(
    output_path,
    index=False
)

print("\nSaved to:", output_path)

print("\nTransformation complete.")
