# Employment Equity Analytics

## 1. Project Overview

This project explores employment equity trends across 500 employers in South Africa between 2013 and 2024.

The objective is to transform raw employment equity data into a structured analytical dataset and develop an interactive Power BI dashboard to investigate workforce composition, demographic representation and occupational distribution.

## 2. Project Objectives

- Inspect and understand the supplied datasets.
- Clean and standardise employment equity records.
- Merge employer metadata with workforce profile data.
- Validate data completeness, consistency and integrity.
- Explore demographic and occupational trends.
- Identify significant workforce patterns and concentrations.
- Communicate findings through an interactive Power BI dashboard.

## 3. Dataset Overview

The final analytical dataset contains:

| Attribute | Description |
|---|---|
| Employers | 500 |
| Reporting period | 2013–2024 |
| Reporting years | 12 |
| Occupational levels | 7 |
| Records | 42,000 |

The dataset combines employer metadata and annual workforce profiles using the employer reference identifier.

## 4. Data Preparation

The data preparation process included:

1. Inspection of the original CSV files.
2. Examination of column structures and data types.
3. Validation of employer reference identifiers.
4. Merging employer metadata with workforce profiles.
5. Standardisation of occupational classifications.
6. Retention of legitimate zero-workforce observations.
7. Identification and preservation of missing metadata.
8. Validation of duplicate business keys and workforce counts.
9. Export of the cleaned analytical dataset.

## 5. Power BI Dashboard

The dashboard contains four analytical pages.

### Page 1 — Executive Overview
Provides a high-level view of workforce observations, employer coverage, female workforce observations and annual workforce trends.

### Page 2 — Demographic Analysis
Explores female representation and population-group composition over time.

### Page 3 — Occupational Analysis
Examines workforce distribution, female representation and population-group representation across occupational levels.

### Page 4 — Industry & Employer Analysis
Compares female representation across industries and identifies the largest employers by workforce size.

## 6. Key Analytical Considerations

- Cumulative workforce figures represent annual observations across reporting years, not unique individuals.
- The dataset covers 500 employers and should not be interpreted as a nationally representative sample.
- Missing employer metadata was retained rather than artificially imputed.
- The KwaZulu-Natal Provincial Department of Education contributes a substantial proportion of the reported workforce.
- Observed demographic patterns are descriptive and do not establish causation.

## 7. Project Deliverables

- Cleaned analytical dataset.
- Python data preparation scripts.
- [Power BI interactive dashboard](dashboard/power_bi/Employment_Equity_Analytics_Final.pbix).
- [PDF dashboard export](dashboard/exports/Employment_Equity_Analytics_Final.pdf).

## Project Documentation

- [Methodology](documentation/methodology/methodology.md) - Data preparation, transformation, validation and analytical approach.
- [Data Dictionary](documentation/reference/data_dictionary.md) - Dataset fields, descriptions and data types.
- [Analytical Findings](documentation/findings/analytical_findings.md) - Key findings, supporting evidence and limitations.
## 8. Tools & Technologies

- Python
- Pandas
- Microsoft Power BI
- DAX
- PowerShell
- CSV

## 9. Conclusion

The project demonstrates an end-to-end analytical workflow, from raw data inspection and preparation through validation, exploratory analysis and visual communication.

The resulting dashboard provides an interactive means of investigating workforce composition and employment equity patterns across the reporting period.

## 10. Data Quality Validation

The cleaned dataset passed automated validation using Python and Pandas.

| Validation | Result |
|---|---:|
| Total records | 42,000 |
| Unique employers | 500 |
| Reporting years | 12 |
| Occupational levels | 7 |
| Duplicate business keys | 0 |
| Missing workforce values | 0 |
| Negative workforce values | 0 |
| Missing demographic values | 0 |
| Negative demographic values | 0 |
| Demographic total mismatches | 0 |
| Employer-year groups | 6,000 |
| Incorrect employer-year record counts | 0 |

Validation script: `src/data_validation/validate_data.py`

Results: `outputs/tables/data_validation_results.csv`

## Testing and Validation

The project includes a pytest-based integration testing framework for its existing validation scripts.

### Install development dependencies

Activate your virtual environment and install the development requirements:

```powershell
python -m pip install -r requirements-dev.txt
```

### Run the test suite

Execute the following command from the project root:

```powershell
python -m pytest -v -p no:cacheprovider
```

### Validation coverage

The integration tests execute four standalone validation scripts:

| Validation script | Scenarios |
|---|---:|
| `test_weighted_rating.py` | 5 |
| `test_data_integrity.py` | 4 |
| `test_error_detection.py` | 5 |
| `test_cross_screenshot.py` | 7 |
| **Total** | **21** |

The pytest framework checks script execution, expected success messages, scenario counts, failure counts and the generation of validation reports.

The original standalone validation scripts are preserved independently of the pytest framework.

