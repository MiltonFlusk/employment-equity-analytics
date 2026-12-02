import pandas as pd
from pathlib import Path

# --------------------------------------------------
# 1. File locations
# --------------------------------------------------

RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------
# 2. Load workforce data
# --------------------------------------------------

workforce = pd.read_csv(
    RAW_DIR / "ee_profile_all.csv",
    dtype={"ee_ref": str}
)

print("Original shape:", workforce.shape)

# --------------------------------------------------
# 3. Preserve original occupational classification
# --------------------------------------------------

workforce["occupation_level_original"] = (
    workforce["occupation_level"]
)

# Standardise category naming in processed data

workforce["occupation_level"] = (
    workforce["occupation_level"]
    .replace({
        "Temporary": "Temporary employees"
    })
)

# --------------------------------------------------
# 4. Standardise demographic column names
# --------------------------------------------------

column_mapping = {
    "African_Female": "african_female",
    "AFRICAN_male": "african_male",
    "coloured_female": "coloured_female",
    "coloured_MALE": "coloured_male",
    "foreign_female": "foreign_female",
    "foriegn_male": "foreign_male",
    "Indian_FEMALE": "indian_female",
    "indian_male": "indian_male",
    "white_female": "white_female",
    "white_male": "white_male"
}

workforce = workforce.rename(
    columns=column_mapping
)

demographic_columns = list(column_mapping.values())

# --------------------------------------------------
# 5. Calculate total employees
# --------------------------------------------------

workforce["total_employees"] = (
    workforce[demographic_columns].sum(axis=1)
)

# --------------------------------------------------
# 6. Validate transformation
# --------------------------------------------------

print("\nTRANSFORMED DATA")

print("Shape:", workforce.shape)

print(
    "Unique employers:",
    workforce["ee_ref"].nunique()
)

print(
    "Unique years:",
    workforce["submission_year"].nunique()
)

print(
    "\nRecords per year:"
)

print(
    workforce.groupby("submission_year").size()
)

print(
    "\nUnique occupational categories:"
)

print(
    workforce["occupation_level"].value_counts()
)

print(
    "\nDuplicate employer-year-category combinations:",
    workforce.duplicated(
        subset=["ee_ref", "submission_year", "occupation_level"]
    ).sum()
)

print(
    "\nNegative workforce counts:",
    (workforce[demographic_columns] < 0).sum().sum()
)

print(
    "\nMissing values:"
)

print(workforce.isna().sum())

# --------------------------------------------------
# 7. Save processed dataset
# --------------------------------------------------

output_path = PROCESSED_DIR / "workforce_long.csv"

workforce.to_csv(
    output_path,
    index=False
)

print("\nSaved to:", output_path)

print("\nTransformation complete.")
