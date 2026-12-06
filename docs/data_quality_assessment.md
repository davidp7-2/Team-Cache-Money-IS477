# Data Quality Assessment

## 1. Hospital General Information Dataset

Completeness: The Hospital General Information dataset contains 5,419 records. All nine hospital identification and descriptive variables assessed, including Facility ID, Facility Name, address, city/town, state, ZIP code, county/parish, hospital type, and hospital ownership, have no missing values. However, Hospital Overall rating is missing for 2,245 records (41.4%). Although this limits the usefulness of overall hospital ratings, the completeness of Facility ID supports integration with the other CMS datasets.

Accuracy: The Hospital General Information dataset was assessed for accuracy by examining Hospital Overall Rating values and Facility ID formatting. All Hospital Overall Rating values fall within the expected range of 1-5 or are marked as "Not Available," indicating that no invalid rating values were identified. Additionally, all Facility IDs follow the expected six-character format, with leading zeros preserved where applicable.

Since the dataset is published by the Centers for Medicare & Medicaid Services (CMS), it is considered a credible source of hospital information. However, the accuracy of individual hospital names, addresses, and reported rating was not independently verified against external sources. Therefore, while the assessed values appear valid, their accuracy cannot be fully confirmed without additional verification. 

Timeliness: The Hospital General Information dataset was last modified on October 26, 2026, so it is considered timely for the purposes of this project. However, this date reflects the dataset's modification rather than necessarily the reporting periods of the underlying hospital ratings. The reporting periods of the HCAHPS and Complications and Deaths datasets were reviewed before integration. Differences in reporting periods were identified and retained as a limitation of the analysis.

Consistency: The Hospital General Information dataset was assessed for consistency by examining Facility IDs, state abbreviations, and other hospital identification variables. All Facility IDs follow a consistent six-character format, and no duplicate Facility IDs were identified among the 5,419 records. State values are consistently represented using two-letter abbreviations, and Hospital Overall Ratings follow a standardized scale of 1-5 or are marked as "Not Available."

Overall, no significant formatting inconsistencies or identification issues were found in the variables assessed. The hospital identification variables are complete and consistently formatted, suggesting that hospitals can be reliably identified within the dataset. Additionally, the uniqueness and consistent formatting of Facility IDs support their use as the primary key when integrating the three CMS datasets.

## 2. HCAHPS Patient Survey Dataset

The full HCAHPS Patient Survey file contains 512,209 records and 22 variables covering 4,787 hospitals. Most of these rows are answer-level percentages (for example, the percent of patients who answered "Always"). Our research questions only need one summary score per hospital per measure, so we reduced the file to the 52,657 "linear mean score" rows and 11 columns using scripts/preprocessing/reduce_hcahps_data.py. The assessment below covers the reduced file.

Completeness: Every hospital has exactly 11 linear-score measures (4,787 hospitals × 11 measures = 52,657 rows), and the identification variables (Facility ID, Facility Name, State, Measure ID, Question, Start Date, End Date) have no missing values. However, 17,666 of the 52,657 linear mean values (33.5%) are "Not Available." Missingness is all-or-nothing at the hospital level: 1,606 hospitals have no scores for any measure, while the remaining 3,181 hospitals have all 11 scores. No hospital has partial scores. Number of Completed Surveys is "Not Available" for 847 hospitals. Every missing score has a CMS footnote code in the Number of Completed Surveys Footnote column (codes 1, 5, 6, 10 and 19 are the most common), so missing values are explained by CMS rather than being unexplained gaps.

Accuracy: Since the dataset is published by CMS, it is considered a credible source of patient experience information. All available linear mean values are whole numbers between 58 and 100, which falls within the documented 0-100 linear scale. Medians range from 77 (communication about medicines) to 91 (nurse and doctor communication). Number of Completed Surveys ranges from 25 to 11,368 per hospital (median 425). Small survey counts make some scores less reliable, so we kept this column for the analysis. Individual hospital results were not independently verified against outside sources.

Timeliness: All records share a single reporting period, January 1, 2025 to December 31, 2025, which makes this the most recent of our three datasets. The Complications and Deaths measures use earlier, multi-year windows ending between March and June 2025, so the HCAHPS period overlaps them only for January to June 2025. This difference in reporting periods is a limitation that will be noted in the analysis. Also, CMS updated the HCAHPS survey for 2025: the Quietness measure from earlier releases was replaced by Restfulness of Environment, and Care Coordination, Staff Responsiveness, and Symptoms After Stay were added. Nurse communication and doctor communication, which our research questions focus on, are unchanged.

Consistency: All Facility IDs are six-character strings. Some end in "F" (164 hospitals, for example 01014F), so IDs must be kept as text rather than numbers. There are no duplicate Facility ID and Measure ID pairs, and no leading or trailing whitespace in any column. Each Measure ID always maps to the same question text, dates use one MM/DD/YYYY format, and missing values are always written as "Not Available." Patient Survey Star Rating is "Not Applicable" on every linear-score row, so it carries no information for this subset.

Integration feasibility: All 4,787 HCAHPS Facility IDs appear in the Complications and Deaths dataset, and 4,768 appear in Hospital General Information. The 19 hospitals missing from Hospital General Information have no HCAHPS scores, so no usable patient experience data is lost. In total, 3,149 hospitals have HCAHPS scores and also appear in both other datasets. Facility names differ from Hospital General Information for 42 hospitals (mostly renamed hospitals, such as WATERBURY HOSPITAL vs. UCONN HEALTH WATERBURY HOSPITAL), which confirms Facility ID rather than name should be the join key. Because the file is in long format (one row per hospital per measure), it will be pivoted to one row per hospital before integration.

## 3. Complications and Deaths Dataset

Completeness: The Hospital Complications and Deaths dataset contains 95,740 records and 18 variables. These include hospital identification variables such as Facility ID, Facility Name, Address, City/Town, State, ZIP Code, County/Parish, and Telephone Number, as well as measure-specific variables such as Measure ID, Measure Name, Compared to National, Denominator, Score, Lower Estimate, Higher Estimate, Footnote, Start Date, and End Date. The dataset contains multiple records for individual hospitals because each hospital reports results for multiple quality measures and reporting periods. Therefore, repeated Facility IDs are expected and do not necessarily indicate duplicate records. Approximately 46% of Score entries are missing, which limits the ability to evaluate certain hospital outcomes. However, hospital identification variables and measure identifiers are complete, allowing hospitals to be reliably identified and integrated with the other datasets.

Accuracy: Since the dataset is published by the Centers for Medicare & Medicaid Services (CMS), it is considered a credible source of hospital quality information. However, individual hospital results were not independently verified against external sources. Score values are heavily concentrated between 1 and 20, although many extend up to 100 and one reaches 100.92. While this range may initially appear unusual, the available documentation does not clearly establish the acceptable range for every measure. 

Timeliness: The dataset includes reporting periods with ending dates as recent as June 30, 2025. While this provides relatively recent historical information, the absence of reporting periods after that date suggests that newer hospital performance data may not be reflected. The dataset remains useful for analyzing hospital outcomes, although it may not represent the most current performance.

Consistency: The dataset was assessed for consistency by examining Facility IDs, state abbreviations, and other hospital identification variables. Facility IDs follow a consistent six-character format, while state values use two-letter abbreviations. Formatting for other variables, including dates, remained consistent as well. The only inconsistency was that the comparison to national benchmarks contained some values that varied slightly but ultimately conveyed the same message. 

Overall, there were no major formatting or consistency issues identified that couldn't be easily addressed. The hospitals in the dataset can be easily identified, and although many entries did not contain a score, the vast majority do allow for analysis to be done. The uniqueness and formatting of Facility IDs allows for identification across all three datasets which ultimately preserves the usefulness and ease of use of the dataset.

## 4. Integration Feasibility

All three datasets share a Facility ID as a common hospital identifier.

- Hospital General Information contains 5,419 unique hospitals.
- HCAHPS Patient Survey contains 4,787 unique hospitals.
- Complications and Deaths contains 4,787 unique hospitals.
- A total of 4,768 hospitals appear in all three datasets.
- No duplicate Facility IDs were identified in Hospital General Information.
- No duplicate Facility ID and Measure ID combinations were identified in the two measure-level datasets.

The consistent formatting of the Facility IDs and the overlap between datasets support the feasibility of integration. The Hospital General information dataset serves as the primary dataset, while the other two datasets provide patient experience and clinical outcome measures.

## 5. Post-Integration Data Quality Assessment

The integrated dataset was assessed using `scripts/integration/profile_integrated_data.py` to determine whether integration was successful and identify any remaining data quality limitations.

**Dataset:** `data/integrated/integrated_hospitals.csv`

**Dimensions:** 5,419 records and 40 columns.

**Unit of observation:** One hospital per Facility ID.

### Completeness

All hospital identification and descriptive variables are complete. However, unavailable hospital ratings, patient experience scores, and clinical outcome measures remain in the integrated dataset.

| Measure | Hospitals | Percentage |
| --- | --- | --- |
| Available overall hospital rating | 3,174 | 58.57% |
| At least one HCAHPS score | 3,181 | 58.70% |
| At least one clinical outcome score | 4,289 | 79.15% |
| Both HCAHPS and clinical outcome scores | 3,149 | 58.11% |
| All 31 patient experience and clinical measures | 651 | 12.01% |

Missingness varies considerably between clinical outcome measures. For example, 21.66% of Hybrid_HWM values are unavailable, compared to 84.11% of MORT_30_CABG values.

Missing values were retained rather than replaced or estimated. The availability of specific measures determines the number of hospitals that can be included in individual analyses.

### Accuracy

Hospital ratings, HCAHPS linear mean scores, and clinical outcome scores were compared against the corresponding values in the cleaned source datasets.

All three comparisons confirmed that the original numerical values were preserved during integration.

Hospital overall ratings remained within the expected range of 1-5, while available HCAHPS linear mean scores ranged from 58 to 100. Clinical outcome scores were assessed within the context of their respective measures because they use different definitions and scales.

These checks provide evidence that integration did not introduce numerical errors. However, the accuracy of the original CMS observations was not independently verified.

### Timeliness

The HCAHPS Patient Survey covers January 1, 2025 through December 31, 2025.

The Complications and Deaths dataset contains multiple reporting periods:

- April 1, 2023 through March 31, 2025.
- July 1, 2024 through June 30, 2025.
- July 1, 2023 through June 30, 2025.
- July 1, 2022 through June 30, 2025.

The reporting periods partially overlap but are not identical. Therefore, the integrated dataset does not represent hospital performance over a single uniform reporting period.

Reporting dates remain available in the cleaned source datasets but were not included in the integrated analytical dataset.

### Consistency

The integrated dataset contains 5,419 unique Facility IDs, with no missing or duplicate identifiers. All Facility IDs retain their original six-character format.

All hospitals from Hospital General Information were retained during integration. The HCAHPS and clinical outcome measures were transformed into separate columns, producing a consistent structure with one record per hospital.

These results confirm that the integration did not introduce duplicate hospital records or remove hospitals from the primary dataset.

### Overall Assessment

The integration was reasonably successful because all primary hospital records were preserved, the original numerical scores remained unchanged, and the resulting dataset contains no duplicate or missing Facility IDs.

The primary remaining limitations are missing measure values and differences in reporting periods. These limitations affect the interpretation and generalizability of the analysis but do not prevent meaningful comparisons between available patient experience scores and clinical outcomes.
