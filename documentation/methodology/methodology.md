# Methodology

## 1. Project scope

This project examines employment equity and workforce composition across 500 South African employers over the 2013–2024 reporting period.

The analytical dataset contains 42,000 employer-year-occupation records, covering seven occupational levels for each employer in each reporting year.

The project focuses on:
- Annual workforce trends.
- Population-group and gender representation.
- Representation across occupational levels.
- Differences between industries and employers.
- The influence of large employers on aggregate results.

The analysis is descriptive. It identifies patterns in the available employer records and does not establish causal relationships or represent the entire South African labour market.

## 2. Source data

The project uses two original CSV files:

| Source file | Purpose |
|---|---|
| `ee_meta.csv` | Employer identification and annual employer attributes. |
| `ee_profile_all.csv` | Workforce counts by employer, reporting year and occupational level. |

Original source files are retained in `data/raw/` and are not modified by the transformation workflow.

## 3. Employer metadata preparation

The employer metadata is initially structured in a wide format, with annual employer attributes stored in separate year-specific columns.

The transformation script reshapes this information into a long format covering 2013 to 2024. Each resulting record represents one employer in one reporting year.

The following employer attributes are retained:

- Employer name.
- Industry sector.
- SETA classification.
- Business type.
- Province.
- City.

Text fields are converted to string values, leading and trailing whitespace is removed, and repeated whitespace is reduced to a single space.

The resulting dataset is saved as:

`data/interim/employer_metadata_long.csv`

## 4. Workforce data preparation

The workforce source contains employee counts by employer, reporting year and occupational level.

The transformation process:

1. Preserves the original occupational classification in `occupation_level_original`.
2. Standardises the `Temporary` occupational category to `Temporary employees`.
3. Renames demographic count columns to consistent lowercase field names.
4. Calculates `total_employees` as the sum of the ten demographic count columns.
5. Retains zero demographic counts rather than treating them as missing observations.

The transformed workforce dataset is saved as:

`data/interim/workforce_long.csv`

## 5. Dataset integration

The transformed workforce and employer metadata datasets are integrated using:

- `ee_ref`
- `submission_year`

Before merging, the metadata dataset is checked for duplicate employer-year keys.

A left join is performed from the workforce dataset to the employer metadata dataset. This preserves workforce records even when corresponding employer metadata is unavailable.

The merge uses Pandas' `many_to_one` validation to check the expected relationship between workforce records and employer-year metadata.

A merge indicator is used to identify matched and unmatched workforce records. The indicator is removed after the merge checks.

The merged dataset is saved as:

`data/interim/employment_equity_merged.csv`

## 6. Data quality and validation

The final cleaned dataset is checked using `src/data_validation/validate_data.py`.

The validation checks include:

- Total number of records.
- Number of unique employers.
- Number of reporting years.
- Number of occupational levels.
- Duplicate employer-year-occupation keys.
- Missing and negative total workforce values.
- Missing and negative demographic counts.
- Differences between calculated demographic totals and `total_employees`.
- Number of employer-year groups.
- Employer-year groups that do not contain seven occupational records.

The recorded validation results are available in:

`outputs/tables/data_validation_results.csv`

The validation results describe structural and numerical consistency within the prepared dataset. They do not independently verify the accuracy of the original employer submissions.

## 7. Treatment of data issues

The project applies the following documented decisions:

| Issue | Treatment |
|---|---|
| Missing employer names | Retained as missing. |
| Missing industry classifications | Retained as missing. |
| Missing SETA classifications | Retained as missing. |
| Inconsistent temporary occupational label | Standardised to `Temporary employees`, with the original label preserved separately. |
| Zero demographic counts | Retained as zero. |
| Original source data | Preserved unchanged. |

Missing employer metadata is not imputed. Zero demographic counts are not automatically interpreted as missing values.

## 8. Analytical approach

The analysis uses descriptive summaries and sensitivity comparisons to investigate workforce patterns.

The analytical work includes:
- Annual workforce summaries.
- Employer-level workforce comparisons.
- Population-group and gender representation.
- Occupational-level representation.
- Employer concentration and sensitivity analysis.
- Industry-level comparisons.
- Investigation of changes in professional workforce counts.

Where a large employer materially influences an aggregate result, sensitivity comparisons are used to examine the effect of excluding that employer.

These comparisons help identify concentration effects. They do not establish why workforce counts changed.

## 9. Limitations

The findings should be interpreted in light of the following limitations:

- The dataset covers 500 employers and is not established as a nationally representative sample.
- Annual workforce observations should not be interpreted as counts of unique individuals across the full reporting period.
- Some employer metadata is missing and has not been imputed.
- Large employers can materially influence aggregate and industry-level results.
- Some industry comparisons may be affected by a small number of employers.
- Changes in occupational classifications or reporting practices may influence observed trends.
- The analysis is descriptive and does not establish causal explanations.
