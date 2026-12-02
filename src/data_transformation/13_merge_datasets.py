import pandas as pd
from pathlib import Path

# --------------------------------------------------
# 1. File locations
# --------------------------------------------------

INTERIM_DIR = Path("data/interim")
INTERIM_DIR.mkdir(parents=True, exist_ok=True)

metadata_path = INTERIM_DIR / "employer_metadata_long.csv"
workforce_path = INTERIM_DIR / "workforce_long.csv"

# --------------------------------------------------
# 2. Load processed datasets
# --------------------------------------------------

metadata = pd.read_csv(
    metadata_path,
    dtype={"ee_ref": str}
)

workforce = pd.read_csv(
    workforce_path,
    dtype={"ee_ref": str}
)

print("Metadata shape:", metadata.shape)
print("Workforce shape:", workforce.shape)

# --------------------------------------------------
# 3. Validate metadata key uniqueness
# --------------------------------------------------

metadata_duplicates = metadata.duplicated(
    subset=["ee_ref", "submission_year"]
).sum()

if metadata_duplicates > 0:
    raise ValueError("Metadata contains duplicate employer-year keys.")

# --------------------------------------------------
# 4. Merge datasets
# --------------------------------------------------

merged = workforce.merge(
    metadata,
    on=["ee_ref", "submission_year"],
    how="left",
    validate="many_to_one",
    indicator=True
)

# --------------------------------------------------
# 5. Validate merge results
# --------------------------------------------------

print("\nMERGE VALIDATION")

print("Merged shape:", merged.shape)

print("\nMerge indicator:")
print(merged["_merge"].value_counts())

unmatched = merged[merged["_merge"] != "both"]

print("\nUnmatched workforce records:", len(unmatched))

print(
    "Unique employers:",
    merged["ee_ref"].nunique()
)

print(
    "Unique years:",
    merged["submission_year"].nunique()
)

print(
    "Duplicate employer-year-category combinations:",
    merged.duplicated(
        subset=[
            "ee_ref",
            "submission_year",
            "occupation_level"
        ]
    ).sum()
)

# --------------------------------------------------
# 6. Remove merge indicator after validation
# --------------------------------------------------

merged = merged.drop(columns=["_merge"])

# --------------------------------------------------
# 7. Save merged dataset
# --------------------------------------------------

output_path = INTERIM_DIR / "employment_equity_merged.csv"

merged.to_csv(
    output_path,
    index=False
)

print("\nSaved to:", output_path)

print("\nMerge complete.")
