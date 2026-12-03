# Data Dictionary

## 1. Overview

This document describes the fields in the cleaned employment equity dataset:

`data/processed/employment_equity_cleaned.csv`

The dataset contains 42,000 records covering 500 employers, 12 reporting years from 2013 to 2024, and seven occupational levels.

Each record represents an employer, reporting year and occupational level combination.

## 2. Identifiers and reporting fields

| Field | Description | Data type |
|---|---|---|
| `submission_year` | Reporting year associated with the workforce record. | `int64` |
| `ee_ref` | Employer reference identifier used to link workforce and employer metadata. | `str` |

The employer reference is read as a string during transformation to preserve its identifier representation.

## 3. Occupational classification fields

| Field | Description | Data type |
|---|---|---|
| `occupation_level` | Standardised occupational category used in the analysis. | `str` |
| `occupation_level_original` | Original occupational category retained from the workforce source. | `str` |

The `Temporary` category is standardised to `Temporary employees` in `occupation_level`. The original value is retained in `occupation_level_original`.

## 4. Workforce fields

| Field | Description | Data type |
|---|---|---|
| `total_employees` | Calculated total workforce count, obtained by summing the ten demographic count fields in the record. | `int64` |

### Demographic count fields

The ten demographic fields record workforce counts by population group and gender.

| Field | Description | Data type |
|---|---|---|
| `african_female` | African female employees. | `int64` |
| `african_male` | African male employees. | `int64` |
| `coloured_female` | Coloured female employees. | `int64` |
| `coloured_male` | Coloured male employees. | `int64` |
| `foreign_female` | Foreign female employees. | `int64` |
| `foreign_male` | Foreign male employees. | `int64` |
| `indian_female` | Indian female employees. | `int64` |
| `indian_male` | Indian male employees. | `int64` |
| `white_female` | White female employees. | `int64` |
| `white_male` | White male employees. | `int64` |

The demographic fields are count variables. Zero values are retained as valid recorded values and are not automatically treated as missing.

## 5. Employer metadata fields

The following fields are sourced from the annual employer metadata:

| Field | Description | Data type |
|---|---|---|
| `employer_name` | Employer registration name for the reporting year. | `str` |
| `industry_sector` | Industry sector associated with the employer for the reporting year. | `str` |
| `seta_classification` | SETA classification associated with the employer for the reporting year. | `str` |
| `business_type` | Business type associated with the employer for the reporting year. | `str` |
| `province` | Physical province associated with the employer for the reporting year. | `str` |
| `city` | Physical city or town associated with the employer for the reporting year. | `str` |

Employer metadata is joined to workforce records using `ee_ref` and `submission_year`.

Some metadata values are missing in the source data. These missing values are retained rather than imputed.

## 6. Dataset structure

The cleaned dataset contains 21 fields:

| Field group | Number of fields |
|---|---:|
| Identifiers and reporting | 2 |
| Occupational classification | 2 |
| Workforce and demographic counts | 11 |
| Employer metadata | 6 |
| **Total** | **21** |

The expected analytical key is the combination of:

- `ee_ref`
- `submission_year`
- `occupation_level`

The validation process checks for duplicate combinations of these fields.
