from pathlib import Path
import pandas as pd

output_dir = Path("outputs/tables")
output_dir.mkdir(parents=True, exist_ok=True)

findings = [
    {
        "finding_id": "F01",
        "topic": "Annual workforce trends",
        "finding": "Total recorded workforce declined between 2013 and 2024.",
        "evidence": "384077 employees in 2013 compared with 356985 in 2024; decline of 7.05%.",
        "interpretation": "The combined workforce recorded across the 500 employers was smaller in 2024.",
        "limitation": "The dataset covers 500 employers and does not establish national employment trends.",
        "priority": "High"
    },
    {
        "finding_id": "F02",
        "topic": "Employer concentration",
        "finding": "One employer materially influences aggregate workforce trends.",
        "evidence": "The largest employer represented 31.70% of workforce in 2013 and 36.50% in 2024. Excluding it, workforce declined 13.59%.",
        "interpretation": "Aggregate trends can conceal different patterns among the remaining employers.",
        "limitation": "The sensitivity comparison excludes one employer; it does not explain the causes of workforce changes.",
        "priority": "High"
    },
    {
        "finding_id": "F03",
        "topic": "Population group representation",
        "finding": "African representation increased between 2013 and 2024.",
        "evidence": "African representation increased from 74.12% to 79.52%, a 5.40 percentage-point increase.",
        "interpretation": "The recorded workforce became more heavily represented by African employees.",
        "limitation": "These are workforce-weighted proportions for the dataset, not national population or employment estimates.",
        "priority": "High"
    },
    {
        "finding_id": "F04",
        "topic": "Gender representation",
        "finding": "Female representation increased between 2013 and 2024.",
        "evidence": "Female representation increased from 47.21% to 53.79%, a 6.58 percentage-point increase.",
        "interpretation": "Women represented a larger share of the recorded workforce by 2024.",
        "limitation": "The largest employer materially influences the aggregate result; the remaining 499 employers were still male-majority in every year.",
        "priority": "High"
    },
    {
        "finding_id": "F05",
        "topic": "Occupational gender representation",
        "finding": "Female representation was lower in top management than in professional positions across most industries.",
        "evidence": "In 2024, female representation in top management was lower than or equal to senior management in every industry.",
        "interpretation": "Gender representation differs across occupational levels, particularly at the most senior levels.",
        "limitation": "Industry-level employer concentration and small management-group counts affect comparisons.",
        "priority": "High"
    },
    {
        "finding_id": "F06",
        "topic": "Professional workforce change",
        "finding": "The 2018-2019 increase in professional employees was heavily influenced by one employer.",
        "evidence": "One employer contributed 98.14% of the net professional workforce increase and 96.73% of the female professional workforce increase.",
        "interpretation": "The overall increase does not represent a broad-based change across the 500 employers.",
        "limitation": "Occupational reclassification or reporting changes are possible explanations, but the available data does not establish the cause.",
        "priority": "High"
    },
    {
        "finding_id": "F07",
        "topic": "Industry comparisons",
        "finding": "Workforce and demographic profiles vary substantially between industries.",
        "evidence": "In 2024, female representation ranged from 21.67% in Mining to 73.62% in Arts, Entertainment and Recreation.",
        "interpretation": "Industry composition is an important dimension when comparing workforce representation.",
        "limitation": "Industry comparisons are based on 500 employers and some industries have very few employers.",
        "priority": "Medium"
    },
    {
        "finding_id": "F08",
        "topic": "Industry concentration",
        "finding": "Several industries are heavily dominated by a single employer.",
        "evidence": "The largest employer represented 98.63% of Arts workforce, 94.80% of Real Estate workforce and 85.72% of Public Administration workforce.",
        "interpretation": "Aggregate industry profiles in these sectors largely reflect one organisation.",
        "limitation": "Removing the largest employer leaves very small workforce samples in some industries.",
        "priority": "High"
    }
]

df = pd.DataFrame(findings)

output_path = output_dir / "findings_register.csv"
df.to_csv(output_path, index=False, encoding="utf-8-sig")

print("\nFINDINGS REGISTER CREATED")
print("=" * 60)
print(f"Total findings: {len(df)}")
print(f"High priority: {(df['priority'] == 'High').sum()}")
print(f"Medium priority: {(df['priority'] == 'Medium').sum()}")
print(f"Saved to: {output_path}")

print("\nREGISTER PREVIEW")
print(df[["finding_id", "topic", "priority"]].to_string(index=False))
