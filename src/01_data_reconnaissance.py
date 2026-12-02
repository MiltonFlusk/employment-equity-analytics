import pandas as pd
from pathlib import Path

# Define the location of our original datasets
DATA_DIR = Path("data/raw")

FILES = [
    "ee_meta.csv",
    "ee_profile_all.csv"
]


def inspect_dataset(filename):
    """Load and inspect a CSV without modifying the source file."""

    file_path = DATA_DIR / filename

    print("\n" + "=" * 70)
    print(f"DATASET: {filename}")
    print("=" * 70)

    # Try common encodings to accommodate different CSV formats
    for encoding in ["utf-8-sig", "cp1252", "latin1"]:
        try:
            df = pd.read_csv(
                file_path,
                sep=None,
                engine="python",
                encoding=encoding
            )
            break
        except UnicodeDecodeError:
            continue

    # Basic dimensions
    print(f"\nRows: {df.shape[0]:,}")
    print(f"Columns: {df.shape[1]:,}")

    # Column names and data types
    print("\nCOLUMN INFORMATION")
    print("-" * 70)

    for column in df.columns:
        print(f"{column:<40} {df[column].dtype}")

    # Missing values
    print("\nMISSING VALUES")
    print("-" * 70)

    missing = df.isnull().sum()
    missing_percentage = (missing / len(df)) * 100

    missing_report = pd.DataFrame({
        "Missing Values": missing,
        "Missing Percentage": missing_percentage.round(2)
    })

    print(missing_report.to_string())

    # Duplicate records
    print("\nDUPLICATE RECORDS")
    print("-" * 70)
    print(f"Duplicate rows: {df.duplicated().sum():,}")

    # Sample records
    print("\nFIRST THREE RECORDS")
    print("-" * 70)
    print(df.head(3).to_string(index=False))

    return df


if __name__ == "__main__":

    datasets = {}

    for filename in FILES:
        datasets[filename] = inspect_dataset(filename)

    print("\n" + "=" * 70)
    print("INITIAL DATA RECONNAISSANCE COMPLETE")
    print("=" * 70)
