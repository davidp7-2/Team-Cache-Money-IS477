# Data Dictionary

## 1. Overview

This data dictionary describes the variables selected for our IS 477 project, which examines whether higher hospital patient experiences scores are associated with lower complication and mortality rates.

Our project uses three datasets from the Centers for Medicare & Medicaid Services (CMS):
- Hospital General Information
- HCAHPS Patient Survey
- Complications & Deaths

This data dictionary documents the three cleaned source datasets and the final integrated dataset, including variable definitions, data types, data quality considerations, and the integration strategy.

## 2. Hospital General Information

**Source:** https://data.cms.gov/provider-data/dataset/xubh-q36u

**Original dataset:** 5,419 records and 38 columns.

**Cleaned dataset:** 5,419 records and 9 columns

**Unit of observation:** One hospital per Facility ID.

### Selected Variables

| Variable | Data Type | Description |
|---|---|---|
| Facility ID | String | Unique six-character hospital identifier used to integrate the three datasets |
| Facility Name | String | Name of hospital |
| Address | String | Street address of the hospital |
| City/Town | String | City or Town where the hospital is located |
| State | String | Two-character abbreviation identifying the state or US territory where the hospital is located |
| ZIP Code | String | Five-digit postal code identifying the hospital's location | 
| Hospital Type | String | CMS classification of the hospital, such as acute care or critical access |
| Hospital Ownership | String | Identifies the hospital's ownership category, such as government, nonprofit, or proprietary |
| Hospital overall rating | Numeric | Overall hospital ratings from 1-5. Unavailable ratings are represented as null |

### Data Quality Considerations

The Hospital General Information dataset was assessed and cleaned before integration.

- All 5,419 Facility IDs were unique and preserved as strings
- 2,245 hospitals (41.4%) had unavailable overall ratings
- All hospital records were retained
- State abbreviations and hospital classification categories were reviewed for consistency
- All ZIP Codes contain five digits and were preserved as strings
- The original 38 columns were reduced to nine relevant attributes.
- The original dataset was preserved without modification

## 3. HCAHPS Patient Survey

**Source:** https://data.cms.gov/provider-data/dataset/dgck-syfz

**Original dataset:** 512,209 records and 22 columns (data/raw/HCAHPS_Patient_Survey.zip)

**Reduced dataset:** 52,657 records and 11 columns (linear mean score rows only)

**Cleaned dataset:** 52,657 records and 10 columns (data/csv/HCAHPS-Survey-Cleaned.csv)

**Unit of observation:** One hospital per patient experience measure (long format; 11 rows per Facility ID).

**Reporting period:** January 1, 2025 to December 31, 2025

### Selected Variables

| Variable | Data Type | Description |
|---|---|---|
| Facility ID | String | Six-character CMS hospital identifier used to integrate the three datasets. Some IDs end in "F", so this must stay a string |
| Facility Name | String | Name of hospital as reported in the HCAHPS file |
| State | String | Two-character state or U.S. territory abbreviation |
| HCAHPS Measure ID | String | Code for the patient experience measure (see table below) |
| HCAHPS Question | String | Plain-language name of the measure |
| HCAHPS Linear Mean Value | Numeric | Hospital's linear mean score on a 0-100 scale; higher means a better patient experience. Null when CMS did not report a score |
| Number of Completed Surveys | Numeric | Number of HCAHPS surveys completed at the hospital during the reporting period. Null when not reported |
| Number of Completed Surveys Footnote | String | CMS footnote code(s) explaining missing or qualified values; blank when no footnote applies |
| Start Date | Date | Start of the reporting period (ISO 8601) |
| End Date | Date | End of the reporting period (ISO 8601) |

### HCAHPS Measures

| HCAHPS Measure ID | Measure |
|---|---|
| H_COMP_1_LINEAR_SCORE | Nurse communication |
| H_COMP_2_LINEAR_SCORE | Doctor communication |
| H_COMP_3_LINEAR_SCORE | Staff responsiveness |
| H_COMP_5_LINEAR_SCORE | Communication about medicines |
| H_COMP_6_LINEAR_SCORE | Discharge information |
| H_COMP_8_LINEAR_SCORE | Restfulness of environment |
| H_COMP_9_LINEAR_SCORE | Care coordination |
| H_CLEAN_LINEAR_SCORE | Cleanliness |
| H_SYMP_LINEAR_SCORE | Symptoms after stay |
| H_HSP_RATING_LINEAR_SCORE | Overall hospital rating |
| H_RECMND_LINEAR_SCORE | Recommend hospital |

### Data Quality Considerations

- 17,666 of 52,657 linear mean values (33.5%) are unavailable and stored as null
- Missingness is hospital-level: 3,181 hospitals have all 11 scores and 1,606 have none
- No duplicate Facility ID / Measure ID pairs
- Patient Survey Star Rating was removed because it is "Not Applicable" on every linear-score row
- The original zip is preserved without modification


## 4. Hospital Complications and Deaths

**Source:** Centers for Medicare & Medicaid Services (CMS), Provider Data Catalog.

**Source URL:** [Hospital Complications and Deaths](https://data.cms.gov/provider-data/dataset/ynj2-r877)

**Original dataset:** 95,740 records and 18 columns.

**Cleaned dataset:** 95,740 records and 18 columns.

**Unit of observation:** One hospital-specific quality measure per record, identified by the combination of Facility ID and Measure ID. Each hospital may have multiple records because it reports results for multiple quality measures.

### Selected Variables

| **Variable** | **Data Type** | **Description** |
|---|---|---|
| Facility ID | String | Unique six-character hospital identifier used to integrate the dataset with Hospital General Information and HCAHPS Patient Survey. |
| Facility Name | String | Name of the hospital. |
| Address | String | Street address of the hospital. |
| City/Town | String | City or town where the hospital is located. |
| State | String | Two-character abbreviation identifying the state or U.S. territory where the hospital is located. |
| ZIP Code | String | Five-digit postal code identifying the hospital's location. |
| County/Parish | String | County or parish where the hospital is located. |
| Telephone Number | String | Primary telephone number for the hospital. |
| Measure ID | String | Unique identifier assigned to the specific hospital quality measure. |
| Measure Name | String | Descriptive name of the quality measure being reported, such as complications following hip or knee replacement or hospital-wide mortality. |
| Compared to National | Categorical | Indicates how the hospital's performance compares with the national rate. |
| Denominator | Integer | Number of eligible cases or observations used to calculate the reported quality measure. |
| Score | Numeric | Reported value for the hospital's performance on the specified quality measure. |
| Lower Estimate | Numeric | Lower bound of the estimated confidence interval, when available. |
| Higher Estimate | Numeric | Upper bound of the estimated confidence interval, when available. |
| Footnote | String | Additional explanatory information or qualifications associated with the reported measure. |
| Start Date | Date | Beginning date of the reporting period used to calculate the quality measure. |
| End Date | Date | Ending date of the reporting period used to calculate the quality measure. |

### Data Quality Considerations

The Hospital Complications and Deaths dataset was assessed and cleaned before integration.

- All 95,740 records were retained.
- Facility IDs were preserved as strings to maintain consistent hospital identifiers and support integration with the other datasets.
- Facility IDs are not unique within this dataset because each hospital can have multiple quality-measure records.
- Measure IDs were retained to distinguish between different quality measures reported for the same hospital.
- The Score column was reviewed for completeness and validity. Score values vary depending on the specific quality measure, so they should not be interpreted as directly comparable across all records.
- Fields containing "Not Available" were preserved as unavailable values rather than converted to zero.
- Lower Estimate and Higher Estimate may be unavailable for certain measures.
- ZIP Codes and telephone numbers were preserved as strings to maintain their formatting.
- Start Date and End Date were retained to identify the reporting period associated with each quality measure.
- The dataset retains all 18 original columns, preserving the information needed for analysis and integration.

### 5. Integration Strategy

The Facility ID column served as the primary linkage key across all three datasets. Facility IDs were retained as strings to maintain their original formatting and ensure consistency across datasets.

Hospital General Information served as the primary dataset for integration, providing hospital characteristics and overall quality ratings. The HCAHPS Patient Survey provided patient experience measures, while Hospital Complications and Deaths provided clinical outcome measures.

Before Integration, the HCAHPS Patient Survey and Hospital Complications and Deaths were transformed from long format to a wide format so the integrated dataset has one row per hospital. Each measure ID became a separate column, with its corresponding score recorded as the value.

The three datasets were integrated using left joins on Facility ID. All 5,419 hospitals from the Hospital General Information were retained, including hospitals with unavailable patient experience or clinical outcome measures.

The integrated dataset consists of 5,419 records and 40 columns, with no duplicate or missing Facility IDs.

### 6. Integrated Dataset

**File:** `data/integrated/integrated_hospitals.csv`

**Source:** Integration of the three datasets from the Medicare & Medicaid Services (CMS) datasets: Hospital General Information, HCAHPS Patient Survey, and Hospital Complications and Deaths.

**Source URLs:** 
- [Hospital Complications and Deaths](https://data.cms.gov/provider-data/dataset/ynj2-r877)
- [Hospital General Information](https://data.cms.gov/provider-data/dataset/xubh-q36u)
- [HCAHPS Patient Survey](https://data.cms.gov/provider-data/dataset/dgck-syfz)

**Input datasets:** 
- Hospital General Information: 5,419 records and 9 columns
- HCAHPS Patient Survey: 52,657 records and 10 columns
- Hospital Complications and Deaths: 95,740 records and 18 columns

**Integrated datset:** 5,419 records and 40 columns

**Unit of observation:** One hospital per Facility ID



The integrated dataset combines hospital characteristics, patient experience scores, and clinical outcome measures. Each record represents a single hospital, allowing for direct comparisons across all three original datasets.

### Selected Variables

| Variable | Data Type | Description |
| --- | --- | --- |
| Facility ID | String | Unique six-character hospital identifier and primary linkage key |
| Facility Name | String | Name of the hospital |
| Address | String | Street address of the hospital |
| City/Town | String | City or town where the hospital is located |
| State | String | State or U.S. territory abbreviation |
| ZIP Code | String | Five-digit postal code |
| Hospital Type | String | CMS hospital classification |
| Hospital Ownership | String | Hospital ownership classification |
| Hospital overall rating | Numeric | Overall CMS hospital quality rating on a 1-5 scale |
| H_CLEAN_LINEAR_SCORE | Numeric | Cleanliness of the hospital environment |
| H_COMP_1_LINEAR_SCORE | Numeric | Communication with nurses |
| H_COMP_2_LINEAR_SCORE | Numeric | Communication with doctors |
| H_COMP_3_LINEAR_SCORE | Numeric | Responsiveness of hospital staff |
| H_COMP_5_LINEAR_SCORE | Numeric | Communication about medicines |
| H_COMP_6_LINEAR_SCORE | Numeric | Discharge information |
| H_COMP_8_LINEAR_SCORE | Numeric | Restfulness of the hospital environment |
| H_COMP_9_LINEAR_SCORE | Numeric | Care coordination |
| H_HSP_RATING_LINEAR_SCORE | Numeric | Overall hospital rating reported by patients |
| H_RECMND_LINEAR_SCORE | Numeric | Patient willingness to recommend the hospital |
| H_SYMP_LINEAR_SCORE | Numeric | Information about symptoms after leaving the hospital |
| COMP_HIP_KNEE | Numeric | Complication rate following hip or knee replacement |
| Hybrid_HWM | Numeric | Hospital-wide risk-standardized mortality rate |
| ISCMR | Numeric | Mortality rate among surgical inpatients with complications |
| MORT_30_AMI | Numeric | 30-day mortality rate for heart attack patients |
| MORT_30_CABG | Numeric | 30-day mortality rate following coronary artery bypass surgery |
| MORT_30_COPD | Numeric | 30-day mortality rate for chronic obstructive pulmonary disease patients |
| MORT_30_HF | Numeric | 30-day mortality rate for heart failure patients |
| MORT_30_PN | Numeric | 30-day mortality rate for pneumonia patients |
| MORT_30_STK | Numeric | 30-day mortality rate for stroke patients |
| PSI_03 | Numeric | Pressure ulcer rate |
| PSI_06 | Numeric | Collapsed lung resulting from medical treatment |
| PSI_08 | Numeric | Fracture rate associated with in-hospital falls |
| PSI_09 | Numeric | Postoperative bleeding or hematoma rate |
| PSI_10 | Numeric | Postoperative acute kidney injury requiring dialysis |
| PSI_11 | Numeric | Postoperative respiratory failure rate |
| PSI_12 | Numeric | Blood clot rate following surgery |
| PSI_13 | Numeric | Postoperative sepsis rate |
| PSI_14 | Numeric | Surgical wound reopening rate |
| PSI_15 | Numeric | Accidental abdominal or pelvic puncture or laceration rate |
| PSI_90 | Numeric | Composite measure of patient safety and adverse events |

### Data Quality Considerations

- All 5,419 hospitals from Hospital General Information were retained
- No duplicate Facility IDs were identified
- No missing Facility IDs were identified
- Facility IDs and ZIP codes were preserved as strings
- Hospital characteristics were obtained from Hospital General Information
- Patient experience and clinical outcome measures were converted from long format to wide format before integration
- Unavailable numeric values are represented as missing values rather than 0
- Missing patient experience and clinical outcome scores were retained to avoid unnecessarily removing hospitals
- Clinical outcome measures have different units, definitions, and reporting periods and should not be directly compared without considering these differences
- The integrated dataset contains hospital-level observations rather than individual patient records
- The dataset supports analysis of associations between patient experiences and clinical outcomes but does not establish causation
