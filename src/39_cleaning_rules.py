import pandas as pd
from pathlib import Path

rules = [
    {
        "column": "employer_name",
        "issue": "Missing employer names",
        "decision": "Retain missing values",
        "reason": "Employer identity remains available through ee_ref.",
        "transformation": "No imputation."
    },
    {
        "column": "industry_sector",
        "issue": "Six employers missing classification in 2022",
        "decision": "Retain missing values",
        "reason": "Industry classification changes between years for some employers.",
        "transformation": "No forward or backward filling."
    },
    {
        "column": "seta_classification",
        "issue": "28 employers missing classification in 2013",
        "decision": "Retain missing values",
        "reason": "Following-year classification does not establish historical classification.",
        "transformation": "No imputation."
    },
    {
        "column": "occupation_level",
        "issue": "Temporary category naming inconsistency",
        "decision": "Standardise category label",
        "reason": "2024 uses Temporary while previous years use Temporary employees.",
        "transformation": "Map Temporary to Temporary employees in the analytical copy."
    },
    {
        "column": "demographic counts",
        "issue": "Zero demographic counts",
        "decision": "Retain zeros",
        "reason": "Zero can represent a valid absence of employees in a demographic group.",
        "transformation": "No replacement or deletion."
    },
    {
        "column": "source data",
        "issue": "Preservation of original data",
        "decision": "Keep raw files unchanged",
        "reason": "Maintain reproducibility and source traceability.",
        "transformation": "Write all processed outputs separately."
    }
]

df = pd.DataFrame(rules)

output_dir = Path("outputs/tables")
output_dir.mkdir(parents=True, exist_ok=True)

output_path = output_dir / "data_cleaning_rules.csv"
df.to_csv(output_path, index=False, encoding="utf-8-sig")

print("\nDATA CLEANING RULES")
print("=" * 70)
print(df[["column", "decision", "transformation"]].to_string(index=False))

print(f"\nSaved to: {output_path}")
print("\nAnalysis complete.")
