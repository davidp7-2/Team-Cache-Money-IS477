# Hospital Patient Experience and Clinical Outcomes (Team Cache Money)

## Overview

This repository contains the code, datasets or data references, documentation, and analysis for our IS477 course project.

## Contributors

- David Podczerwinski
- John Lewis
- Eshan Patel
- Elle Crisostomo

## Repository Structure

- [Project Plan](ProjectPlan.md) — Original project objectives, research questions, and timeline.
- [Status Report](StatusReport.md) — Interim project progress and contributions.
- [data/raw/](data/raw/) — Original CMS datasets, checksums, and reduced HCAHPS data.
- [data/csv/](data/csv/) — Cleaned datasets.
- [data/integrated/](data/integrated/) — Final integrated hospital dataset.
- [scripts/](scripts/) — Acquisition, profiling, integration, analysis, and workflow scripts.
- [openrefine/](openrefine/) — JSON cleaning operation histories.
- [docs/](docs/) — Supporting documentation, metadata, and data dictionary.
- [outputs/](outputs/) — Analytical tables and visualizations.
- [requirements.txt](requirements.txt) — Python dependencies.
- [LICENSE](LICENSE) — Software license.


## Summary

The quality of a hospital is often determined by clinical outcomes such as complication rates and mortality. However, these measures do not fully capture a patient's experience. The communication of doctors and nurses with patients, for instance, can greatly affect how care is perceived by a patient. This project examines whether hospitals with higher patient experience scores also tend to have lower complication rates and mortality measures. The main research question was: Is there an association between hospital patient experience scores and reported complication and mortality measures across U.S. hospitals? Additional questions analyzed whether these relationships changed alongside the patient experience measure or clinical outcome being considered.

The analysis used three datasets published by the Centers for Medicare and Medicaid Services (CMS). Hospital General Information has basic information about each hospital including location, ownership, type, and overall rating. The HCAHPS Patient Survey contains measures of patient experience with a particular emphasis on nurse communication, doctor communication, and overall hospital ratings. The Complications and Deaths dataset includes metrics related to patient safety, complications, and mortality. The use of these sources made it possible to compare how patients rated their care with the clinical outcomes that hospitals report.

Before the analysis, the datasets were reviewed, cleaned and combined with Python, OpenRefine, and DuckDB. Facility ID acted as the common identifier across the three sources. The HCAHPS and Complications and Deaths dataset contained multiple records for each hospital, so their measures were reorganized and combined to create one entry per hospital. The final dataset contained 5,419 hospitals and 40 columns with each hospital appearing once. Missing values were left as they originally appeared in the source data rather than being estimated. As a result, the number of hospitals included in each comparison was dependent on how much information was available for each measure.

The three patient experience measures were compared with seven clinical outcomes: 30-day mortality rates for pneumonia, heart failure, COPD, the PSI 90 patient safety composite, pressure ulcers, fall-associated fractures, and complications following hip or knee replacement. Descriptive statistics and Pearson correlations were used to examine data, and scatterplots and a correlation heatmap helped to show the direction and strength of relationships. Depending on which measures were being compared, the number of hospitals in each correlation ranged from 1,642 to 2,974.

The results showed that there were weak relationships between patient experience and clinical outcomes. Of the 21 correlations calculated, thirteen were negative and eight were positive. Eight were statistically significant at the 0.05 level, although none showed a strong relationship. Nurse and doctor communication scores were mainly correlated with 30-day heart failure mortality (0.140 and 0.110) which was different than the team's original expectations. Overall, the patient ratings had negative correlations to six of the seven clinical measures. The largest negative relationships were with pneumonia mortality and the PSI 90 composite which were both at approximately -0.093.

The team conducted a sensitivity analysis to see whether the highest PSI 90 value (3.87) may have affected the results. After removing this observation, the three related correlation coefficients each changed minimally (<0.01) suggesting that the observation minimally affected the overall findings. 

Overall, the results didn't provide strong support that hospitals with higher patient experience scores consistently provided better clinical outcomes. While some relationships were statistically significant, the overall strength was limited. The analysis also looked at associations, not cause and effect. Missing data and differences in reporting periods acted as limitations. Ultimately, these findings suggest that patient experience scores alone may not be reliable indicators of a hospital's clinical outcomes.

## Data Lifecycle

Our project follows the [USGS Science Data Lifecycle Model](https://www.usgs.gov/data-management/data-lifecycle), which consists of six primary stages: Plan, Acquire, Process, Analyze, Preserve, and Publish/Share.

| Lifecycle Stage | Application to Our Project |
|-----------------|----------------------------|
| Plan | Established our research questions, selected complementary datasets, assigned team responsibilities, and developed a timeline in our [Project Plan](ProjectPlan.md). |
| Acquire | Obtained three datasets from CMS, preserved their original versions, and implemented SHA-256 integrity verification, as described in our [Data Acquisition Documentation](docs/data_acquisition.md). |
| Process | Conducted pre-integration profiling, cleaned the datasets using OpenRefine, and integrated them using DuckDB. These procedures are documented in our [Data Cleaning Documentation](docs/data_cleaning.md) and [Data Integration Documentation](docs/data_integration.md). |
| Analyze | Calculated descriptive statistics, Pearson correlations, and sensitivity analysis results using our [Analysis Script](scripts/analysis/analyze_hospitals.py). |
| Preserve | Retained the [original datasets](data/raw/), [cleaned datasets](data/csv/), [cleaning recipes](openrefine/), and [integrated dataset](data/integrated/integrated_hospitals.csv) to support future reproducibility. |
| Publish/Share | Made our datasets, software, documentation, and [analytical outputs](outputs/) publicly accessible through GitHub, with the completed project to be published as a final-project release. |

The project also incorporates the three cross-cutting elements of the USGS model:

- **Describe (Metadata and Documentation):** Created a [data dictionary](docs/data_dictionary.md), machine-readable [Schema.org metadata](docs/metadata.json), and supporting documentation to improve the understandability and reuse of our data.
- **Manage Quality:** Conducted [pre-integration and post-integration quality assessments](docs/data_quality_assessment.md) and implemented integrity verification and validation checks throughout the workflow.
- **Backup & Secure:** Used Git version control, preserved original dataset versions, and maintained separate raw, cleaned, and integrated datasets to reduce the risk of data loss or unintended modification.

## Data profile

We used three datasets from the CMS Provider Data Catalog. Each one covers a different part of the question. Hospital General Information tells us about each hospital, the HCAHPS Patient Survey tells us how patients rated their stay, and Complications and Deaths tells us about clinical outcomes. All three have a six-character Facility ID for each hospital, and that is how we linked them. All of the files are in the repo and none are over 50 MB, so we did not need Box.

| Dataset | Raw file | Raw size | Cleaned file | One row is |
|---|---|---|---|---|
| Hospital General Information | [Hospital_General_Information.csv](data/raw/Hospital_General_Information.csv) | 5,419 rows, 38 columns | [Hospital-General-Information-Cleaned.csv](data/csv/Hospital-General-Information-Cleaned.csv) (9 columns) | a hospital |
| HCAHPS Patient Survey | [HCAHPS_Patient_Survey.zip](data/raw/HCAHPS_Patient_Survey.zip) | 512,209 rows, 22 columns | [HCAHPS-Survey-Cleaned.csv](data/csv/HCAHPS-Survey-Cleaned.csv) (52,657 rows, 10 columns) | a hospital and one survey measure |
| Complications and Deaths | [Complications_and_Deaths-Hospital.csv](data/raw/Complications_and_Deaths-Hospital.csv) | 95,740 rows, 18 columns | [Complications-Deaths-Cleaned.csv](data/csv/Complications-Deaths-Cleaned.csv) (18 columns) | a hospital and one clinical measure |

Each raw file has a SHA-256 checksum file next to it in [data/raw/](data/raw/), and the scripts in [scripts/acquisitions/](scripts/acquisitions/) check them. Definitions for each variable are in the [data dictionary](docs/data_dictionary.md).

### Hospital General Information

Source: [CMS dataset xubh-q36u](https://data.cms.gov/provider-data/dataset/xubh-q36u)

This is one CSV file (1.5 MB) with 5,419 hospitals and 38 columns. Each Facility ID shows up only once, so we used this file as the base for the integrated dataset.

The columns include:
- the hospital's name, address, city, state, ZIP code, county, and phone number
- hospital type and ownership
- whether it has emergency services and a birthing-friendly designation
- the CMS overall star rating (1 to 5)
- about 25 count columns showing how many of the hospital's measures were better, the same, or worse than the national rate

Some things we noticed:
- Most hospitals are acute care (3,107), then critical access (1,382) and psychiatric (624).
- The most common ownership types are private non-profit (2,322) and proprietary (1,063).
- There are 56 values in the State column because U.S. territories are included.
- Only 3,174 hospitals (58.6%) have a star rating. The rest say "Not Available."
- Most ratings are in the middle: 198 hospitals have 1 star, 661 have 2, 985 have 3, 946 have 4, and 384 have 5.
- Facility IDs and ZIP codes start with zeros in some rows, so they have to be read as text.

How it fits our question: this file gives us the list of hospitals and basic info about each one. We kept 9 of the 38 columns. The rest either repeated what is in the other datasets or were not needed.

### HCAHPS Patient Survey

Source: [CMS dataset dgck-syfz](https://data.cms.gov/provider-data/dataset/dgck-syfz)

The full CSV is 173 MB, so we keep it zipped (11.5 MB). It has 512,209 rows and 22 columns, with 107 rows for each hospital. For each survey topic, CMS gives the results a few different ways:
- the percent of patients who picked each answer ("Always," "Usually," "Sometimes/Never")
- a 1 to 5 star rating
- a linear mean score from 0 to 100

We only needed the linear mean scores. [reduce_hcahps_data.py](scripts/preprocessing/reduce_hcahps_data.py) keeps those 52,657 rows (4,787 hospitals with 11 measures each) and 11 columns, and saves them to [HCAHPS_Patient_Survey_Reduced.csv](data/raw/HCAHPS_Patient_Survey_Reduced.csv). That file is what we loaded into OpenRefine.

The 11 measures are:
- nurse communication
- doctor communication
- staff responsiveness
- communication about medicines
- discharge information
- restfulness of environment
- care coordination
- cleanliness
- symptoms after stay
- overall hospital rating
- recommend the hospital

Each row also has the number of completed surveys and a CMS footnote code that explains missing values.

Some things we noticed:
- Every row covers January 1 to December 31, 2025.
- Scores go from 58 to 100. Nurse communication has the highest average (91.3) and communication about medicines has the lowest (77.2).
- 3,181 hospitals have all 11 scores and 1,606 have none. No hospital is only partly missing. Every missing score has a footnote code explaining why.
- Hospitals had between 25 and 11,368 completed surveys. The median is 425.
- 164 Facility IDs end in "F" (like 01014F), so IDs have to be kept as text.
- CMS changed the survey for 2025. Quietness was replaced by restfulness of environment, and care coordination, staff responsiveness, and symptoms after stay were added.

How it fits our question: all of our patient experience variables come from this dataset. The main ones we used are nurse communication (H_COMP_1), doctor communication (H_COMP_2), and overall hospital rating (H_HSP_RATING).

### Complications and Deaths

Source: [CMS dataset ynj2-r877](https://data.cms.gov/provider-data/dataset/ynj2-r877)

This is one CSV file (22.7 MB) with 95,740 rows and 18 columns. There are 4,787 hospitals and 20 measures, with one row for each hospital and measure.

The measures are:
- 30-day death rates for heart attack, heart failure, pneumonia, COPD, stroke, and CABG surgery, plus a hospital-wide death rate
- complications after hip or knee replacement, and a surgical complications death rate
- patient safety indicators (PSIs) like pressure ulcers, falls with a fracture, and sepsis after surgery, plus PSI 90, which combines several of them

Each row has a Score, a Denominator (number of patients), lower and upper estimates, and a "Compared to National" column. It also repeats the hospital's name and address.

Some things we noticed:
- 44,058 Scores (46.0%) are missing. Each one has a CMS footnote code that explains why. The most common codes are 13, 1, and 5.
- The measures use different scales. Death rates are percents, while PSIs are rates or ratios. Scores go from under 1 (PSI 06) to over 100 (ISCMR), so we looked at each measure separately.
- "Compared to National" used two wordings for the same thing, like "Better Than the National Rate" and "Better Than the National Value." We fixed this in cleaning.
- There are four reporting periods. They all end between March 31 and June 30, 2025, and the longest starts July 1, 2022.

How it fits our question: all of our clinical outcome variables come from this dataset. We used seven of them in the analysis: 30-day pneumonia, heart failure, and COPD death rates, PSI 90, pressure ulcers (PSI 03), falls with a fracture (PSI 08), and hip/knee complications.

### Integrated dataset

[integrated_hospitals.py](scripts/integration/integrated_hospitals.py) creates [integrated_hospitals.csv](data/integrated/integrated_hospitals.csv). It has 5,419 rows (one per hospital) and 40 columns: 9 from Hospital General Information, 11 HCAHPS scores, and 20 Complications and Deaths scores. The survey and outcome data were turned from long format into one column per measure before joining. We used left joins on Hospital General Information, so every hospital stays in the file even if it has no survey or outcome data. Only 19 hospitals in the other two datasets are not in Hospital General Information, and none of them have survey scores, so we did not lose any patient experience data.

### Legal and ethical constraints

- **License:** All three datasets were made by CMS, a U.S. government agency, so they are in the public domain. We are allowed to download, change, and share them in this repo. CMS asks for credit, which we give in the References section. Our cleaned and integrated data are shared under CC0 1.0 and our code under the MIT License (see [data_license.md](docs/data_license.md) and [LICENSE](LICENSE)).
- **Privacy:** The data is at the hospital level only. There is no information about individual patients. CMS already hides results when too few patients or surveys are involved. We left those as missing instead of filling them in.
- **Fair comparison:** Hospital names and addresses are public. Since our results involve real hospitals, we only report associations. We did not control for things like patient mix, hospital size, or different reporting periods, so the results should not be used to rank hospitals or to say one thing causes another.

## Data quality

The three datasets were obtained from the Centers for Medicare & Medicaid Services (CMS). They were evaluated across four dimensions: accuracy, completeness, timeliness, and consistency. These assessments were done both before and after data integration to assess the potential limitations and determine whether the datasets were fit for analysis. This was also done to ensure that the integrity of the original data was preserved. 

The complete quality assessment is documented in our [Data Quality Assessment](docs/data_quality_assessment.md). Pre-integration profiling was performed using [profile_raw_data.py](scripts/preprocessing/profile_raw_data.py), while post-integration profiling was performed using [profile_integrated_data.py](scripts/integration/profile_integrated_data.py).

### Accuracy

Accuracy was assessed by examining whether values fell into expected ranges, if identifiers followed appropriate formats, and ensuring that numerical information was preserved. Because the datasets were all published by CMS, they were considered to be credible sources for hospital information, patient experiences, and patient outcomes. These observations were not verified against external sources, however, so the accuracy of the data cannot be fully confirmed. 

The Hospital General Information dataset contained hospital ratings falling between 1-5 which were determined to be valid. Unavailable ratings were classified as "Not Available". Facility IDs followed expected formatting.

The HCAHPS Patient Survey dataset contained scores between 58-100 which was consistent with the documented 0-100 scale. The Number of Completed Surveys variable was retained because differences in survey population could alter the reliability of individual hospital scores.

The Complications and Deaths dataset's accuracy was more difficult to assess. The Score values were concentrated between 1-20 with many extending up to 100 with one observation above 100. Different clinical measures use different definitions and scales. This makes it hard to automatically classify these as errors. After integration, values were compared to the cleaned source datasets, confirming that scores were preserved.

### Completeness

Completeness varied across the datasets, particularly for hospital rankings and clinical outcome measures. The Hospital General Information dataset contained 5,419 records. All hospital identification and description variables were complete. This includes Facility ID, Facility Name, address, city, state, ZIP code, hospital type, and hospital ownership. 2,245 overall hospital ratings were missing (41.4% of the dataset). This limited the number of hospitals available for comparison.

The reduced HCAHPS Patient Survey dataset contained 52,657 records covering 4,787 hospitals and 11 patient experience measures. All identification variables were complete, but 17,666 linear mean values (33.5% of the dataset) were marked as "Not Available". Missing scores followed a pattern with 1,606 hospitals having no available scores across the measures and the remaining 3,181 hospitals having all 11 scores available. CMS footnote codes were provided explaining why information was not available.

The Complications and Deaths dataset contained 95,740 records and 18 variables. Approximately 46% of Score entries were missing which limited the number of observations available for some clinical measures. Hospital identification fields were complete which did allow hospitals to be matched across datasets. 

After integration, the resulting dataset contained 5,419 hospitals and 40 columns. Of these hospitals 3,181 (58.7%) had at least one available HCAHPS score, while 4,289 (79.2%) had at least one available clinical outcome score. Only 651 (12.0%) had all 31 patient experience and clinical measures available. Missing values were retained to avoid introducing inaccuracies. As a result, the number of hospitals included in each analysis depended on the availability of the measures being compared.

### Timeliness

The datasets contain relatively recent information, although reporting periods were not identical. The Hospital General Information datast was last modified on October 26, 2026. However, this date represents when the data was updated and not necessarily the reporting period of the hospital ratings. 

The HCAHPS Patient Survey dataset covered Januray 1, 2025 to December 31, 2025, making it the most recent reporting period among the three datasets. The Complications and Deaths dataset contained multiple reporting periods with ending dates ranging from March 31, 2025 to June 30, 2025. This means that the two datasets only partially overlap. As a result, patient experience scores and clinical outcomes may reflect hospital performance during different timeframes.

Although the data is relatively recent, these discrepancies could create a limitation when comparing patient experiences with clinical outcomes.

### Consistency

Consistency was assessed by looking at Facility IDs, variable formatting, missing-value indicators, and duplicate records. Facility ID was particularly important as the common identifier across datasets. All Facility IDs followed a consistent six-character format with some having a leading zero or "F" suffix. These needed to be preserved as text rather than being converted into numbers. The Hospital General Information dataset contained 5,419 unique IDs and no duplicates. The HCAHPS and Complications and Deaths datasets contained multiple entries for each hospital because of multiple measurements for each. No Facility ID + Measure ID duplicate combinations were identified.   

Some differences in formatting were identified such as the "Compared to National" variable in the Complications and Deaths dataset having small wording variations that conveyed the same meaning. These were addressed during cleaning. Missing values were also represented differently which required standardization. 

The final integrated dataset contained all of the original 5,419 unique hospitals with no missing or duplicate Facility IDs. Patient experience and clinical outcome measures were added using Facility ID. 

Overall, the three datasets were suitable for the project. The primary limitations were missing values, differences in reporting periods, and the inability to independently verify the original CMS observations. These were considered when interpreting results and determining the number of hospitals for each comparison.

## Data cleaning

Data cleaning was performed with a combination of Python and OpenRefine. Each dataset was reviewed separately before being integrated to assess missing values, inconsistent formatting, and unnecessary information. The original datasets were preserved and cleaned versions were saved separately. This was so the cleaning process could be repeated without changing the original files. 

The complete cleaning procedures and their justifications are documented in our [Data Cleaning Documentation](docs/data_cleaning.md). The operation histories for all three datasets are preserved as JSON recipes in the [openrefine/](openrefine/) directory.

### Hospital General Information

The Hospital General Information dataset contained 5,419 records and 38 columns. It was well-structured and required few changes. The primary goal was to standardize missing values and remove information irrelevant to the research questions or integration process.

The dataset was cleaned using OpenRefine. First, "Not Available" entries in the Hospital Overall Rating column were converted to null values allowing missing ratings to be recognized as unavailable instead of being treated like data. These values were then converted into numeric values, easing later analysis.

Next, 29 unnecessary columns were removed leaving 9 relevant variables: Facility ID, Facility Name, Address, City/Town, State, ZIP Code, Hospital Type, Hospital Ownership, and Hospital Overall Rating. These fields provided necessary information about the hospital and reduced the size of the dataset. All 5,419 hospital records were retained including those without an Overall Rating. Facility IDs were kept as a six-character text value to preserve leading zeros, and ZIP codes were checked to ensure they contained 5 digits. 

The cleaning operations can be reproduced by applying the [Hospital General Information OpenRefine Recipe](openrefine/hospital_general_cleaning.json) to the [original dataset](data/raw/Hospital_General_Information.csv). The resulting [cleaned dataset](data/csv/Hospital-General-Information-Cleaned.csv) contains 5,419 records and 9 columns.

### HCAHPS Patient Survey

The original HCAHPS dataset contained 512,209 records and 22 columns. The research was focused on patient experience scores rather than individual survey responses, so the data was first reduced using a Python script. The script retained only records with Measure IDs ending in "_LINEAR_SCORE" which resulted in 52,657 records covering 4,787 hospitals. Eleven relevant columns were retained. This reduced the dataset to information relevant to the research questions and made the dataset easier to store and process.

The reduced dataset was then cleaned using OpenRefine. First, "Not Available" entries in the HCAHPS Linear Mean Value column were converted to null values, and available scores were converted into numeric values. This process was also applied to Number of Completed Surveys so that survey counts could be used in later analysis. The Start Date and End Date columns were converted from text into standardized ISO 8601 dates which made reporting periods easier to compare. Patient Survey Star Rating was removed because every entry was marked as "Not Applicable" and would not contribute toward the analysis. 

The final cleaned dataset contained 52,657 records and 10 columns. All hospital records were preserved, including those without available patient experience scores. Missing scores were not estimated because CMS provides footnotes with an explanation for the missing score. This column was preserved.

The cleaning operations can be reproduced by applying the [HCAHPS OpenRefine Recipe](openrefine/HCAHPS-Survey-Cleaning.json) to the [reduced HCAHPS dataset](data/raw/HCAHPS_Patient_Survey_Reduced.csv). The resulting [cleaned dataset](data/csv/HCAHPS-Survey-Cleaned.csv) contains 52,657 records and 10 columns.

### Complications and Deaths

The Complications and Deaths dataset contained 95,740 records and 18 columns. It included multiple records for each hospital because each record represents a different clinical measure. All records and columns were retained because they contained information relevant to hospital outcomes.

OpenRefine was used for several formatting changes. Firstly, Facility IDs and ZIP codes were converted into text to preserve the original formatting, and leading and trailing spaces were removed. The Compared to National column contained variations of wording for with the same meaning (i.e. "Better Than the National Value" vs "Better Than the National Rate"). These descriptions were standardized for identical meanings. The Denominator, Score, Lower Estimate, and Higher Estimate columns were converted into numeric values to simplify later analysis. Entries that couldn't be converted were made null to prevent missing information being treated as actual results. Start Date and End Date were also converted to ISO 8601 dates to standardized with the HCAHPS dataset. 

All 95,790 records and 18 columns were preserved. Missing Score values were not estimated or replaced in order to prevent inaccurate information.

The cleaning operations can be reproduced by applying the [Complications and Deaths OpenRefine Recipe](openrefine/Complications-Deaths-Cleaning.json) to the [original dataset](data/raw/Complications_and_Deaths-Hospital.csv). The resulting [cleaned dataset](data/csv/Complications-Deaths-Cleaned.csv) contains 95,740 records and 18 columns.

### Data Integration

After cleaning, the three datasets were combined using Python and DuckDB SQL through the [Data Integration Script](scripts/integration/integrated_hospitals.py). Facility ID acted as the common identifier across the sources. The complete integration strategy, transformations, and validation procedures are documented in our [Data Integration Documentation](docs/data_integration.md).

Because the HCAHPS and Complications and Deaths datasets contained multiple records per hospital, they needed to be reorganized. SQL PIVOT was used to convert each of the individual patient experiences and clinical outcome measures into different columns for each hospital. This created one record per hospital. The transformed datasets were then joined to Hospital General Information using LEFT JOIN. Hospital General Information acted as the primary dataset which ensured that all 5,419 original entries remained in the final integrated dataset even if patient experience or clinical outcome scores were not available for a particular hospital.

The final [integrated hospital dataset](data/integrated/integrated_hospitals.csv) was evaluated using the [post-integration profiling script](scripts/integration/profile_integrated_data.py). Definitions and data types for the integrated variables are available in our [Data Dictionary](docs/data_dictionary.md).

The final dataset contained 5,419 records and 40 columns with one record per hospital. Validation checks were conducted and confirmed that all 5,419 Facility IDs were unique and no duplicate hospital records were created. Missing values were preserved as null. 

Overall, the cleaning and integration process reduced unnecessary information, standardized values, and created a consistent structure for analyzing patient experiences to clinical outcomes. The original CMS files were preserved separately, and cleaning and integration steps were documented through OpenRefine recipes and Python scripts to simplify future reproduction.

## Findings
Following the cleaning and integration of the three CMS datasets, we analyzed whether higher patient experience scores were associated with lower complication and mortality measures across U.S. hospitals. Of the 40 variables found in the integrated dataset, 10 were chosen for analysis and determining their importance to our research questions and the data that was available. Of the 10 variables, 3 included patient experience measures while the other 7 measured patient clinical outcomes. Using Python, descriptive statistics, Pearson correlation coefficients, scatterplots, and a correlation heatmap were produced to examine the direction and strength of the relationships between the patient experience variables and clinical outcomes.

The analysis was conducted using the [analysis script](scripts/analysis/analyze_hospitals.py) on the [complete integrated hospital dataset](data/integrated/integrated_hospitals.csv).

Of the 5,419 hospitals listed in the integrated dataset, 3,181 had available patient experience scores. The 3 chosen patient experience measures were nurse communication with a mean of 91.29, doctor communication with a mean of 90.62, and overall patient-reported hospital ratings which had a mean of 87.80. Due to the differences in available data across the clinical outcome measures, missing values were excluded on a pairwise basis instead of removing the hospitals from the entire analysis. This meant that the number of hospitals that were included in each correlation analysis ranged from 1,642 to 2,974.

The [descriptive statistics](outputs/tables/descriptive_statistics.csv) and [variable availability assessment](outputs/tables/variable_availability.csv) show further information on the distribution and completeness of the chosen variables.

The results showed that the relationships between patient experience scores and mortality rates were relatively weak and were inconsistent. Both nurse communication and doctor communication had weak positive correlations with 30-day heart failure mortality at correlation coefficients of 0.140 and 0.110. These findings were different from our initial expectation that higher patient experience scores would be associated with lower mortality rates. Overall patient-reported hospital ratings had negative correlations with pneumonia mortality at a correlation coefficient of -0.093 and COPD mortality with a correlation coefficient of -0.056. However, the remaining relationships between patient experience and mortality could be deemed as negligible.

Similarly, the relationships between patient experience scores and complication measures were also relatively weak. Overall patient-reported hospital ratings had negative correlations with all of the 4 selected complication measures. Of the 4, the PSI 90 composite score of patient safety had the strongest negative correlation with a coefficient of -0.093. A similar trend was observed between nurse communication and PSI 90, with a negative correlation coefficient of -0.071. Doctor communication and overall patient-reported hospital ratings also had negative correlations with complications following hip or knee replacements. Doctor communication had a correlation coefficient of -0.054 and patient reports had a correlation coefficient of -0.070. The relationships involving the complications of pressure ulcers and fall-associated fractures were negligible, as none were statistically significant at the 0.05 significance level.

Of the 21 correlations that were conducted, 13 were negative and 8 were positive. Overall patient-reported hospital ratings were the most consistent with our initial expectations. They had negative correlations with six of the seven, with the only clinical outcome with a positive correlation being heart failure mortality at 0.025. Although eight relationships were statistically significant at the unadjusted 0.05 significance level, all correlation coefficients were relatively small. A sensitivity analysis was conducted to determine whether an unusually high PSI 90 score of 3.87 had impacted the results. After temporarily removing this observation, all three PSI 90 correlation coefficients changed by less than 0.01 in absolute magnitude. These results indicate that the observation did not substantially influence our findings.

The complete [correlation results](outputs/tables/correlation_results.csv) and [sensitivity analysis](outputs/tables/psi90_sensitivity.csv) provide further information on these findings.

Overall, the findings did not strongly support our initial hypothesis that higher patient experience scores would be consistently associated with lower complication and mortality measures. Although there were several statistically significant relationships that were identified, their strengths were all relatively weak. These results suggest that patient experience scores alone may not be strong enough indicators of clinical outcomes and that additional hospital characteristics should be included in future analysis. Also, since the analysis was conducted using observational data, the observed relationships should not be interpreted as causal.After temporarily removing this observation, all three PSI 90 correlation coefficients changed by less than 0.01 in absolute magnitude.

### Correlation Heatmap

![Correlation Heatmap](outputs/figures/correlation_heatmap.png)

The heatmap above illustrates the direction and strength of all 21 correlations between the selected patient experience and clinical outcome measures.

Additional visualizations:

- [Nurse Communication vs. Pneumonia Mortality](outputs/figures/nurse_vs_pneumonia.png)
- [Nurse Communication vs. Heart Failure Mortality](outputs/figures/nurse_vs_heart_failure.png)
- [Patient-Reported Hospital Rating vs. PSI 90](outputs/figures/rating_vs_psi90.png)

## Future Work

Throughout this project, we learned about the importance of data curation and saw how each stage of the process can influence our analysis and final findings. Although all of the three included datasets were obtained from CMS, there were differences in their structures, formatting, completeness, and reporting periods that all required careful consideration during both the data cleaning and integration processes. Also, we learned about the importance of assessing data quality before carrying out any statistical analysis. The availability of certain variables in our dataset impacted which of them could be included measures in our analysis. Maintaining detailed documentation in each stage of the project helped us to ensure transparency, reproducibility, and the potential for future reuse of the created integrated dataset.

One area for improvement in future work is addressing the completeness of the overall integrated dataset. Although there were 5,419 hospitals in the integrated dataset, only 3,181 had available scores for the chosen patient experience measures. The availability of clinical outcome measures also varied considerably across hospitals. Future work could investigate why certain hospitals had missing values and whether or not missing data was associated with certain characteristics, such as hospital type or ownership. Also, further examining of the footnotes provided in the original CMS datasets might provide greater insight into why certain measures were unavailable. Understanding these patterns could be helpful in determining whether excluding hospitals with missing values introduced bias into the analysis and if our findings are representative of hospitals across the United States.

Another area for improvement for the future is accounting for differences in reporting periods across the included datasets. Although all three were obtained from the same source, patient experience and clinical outcome measures did not exactly represent the same time periods. These differences could have impactedour results, as patient experience scores might not directly reflect the conditions of the hospital during the period in which the clinical outcomes were recorded. In the future, datasets with more closely aligned reporting periods could be selected, and the start and end dates of each measure could be retained within the integrated dataset. This change could improve the comparability of the data and allow for more accurate interpretations of the relationships between patient experience and clinical outcomes. 

Future work can also involve expanding the integrated dataset to include additional variables that might impact patient experience and clinical outcomes. Incorporating hospital characteristics such as hospital size, staffing levels, patient demographic information, and severity of patient's conditions could provide greater context for interpreting the relationships we observed in our analysis. Retaining information from the original CMS datasets, such as the number of completed patient surveys and confidence intervals, could also help assess the reliability of individual measurements. Including these additional variables could provide a more comprehensive and complete understanding of the differences between hospitals, while helping account for factors that were not considered in our initial analysis. 

Alternative statistical methods could also be used in future work to further examine the relationship between patient experience and clinical outcomes. For our analysis, we primarily relied on Pearson correlation coefficients, which are used to measure the strength and direction of linear relationships between two variables. This method does not account for other factors that might be impact these relationships, and also does not capture nonlinear patterns. Future analysis could incorporate multiple regression models to account for additional hospital characteristics. There are other statistical methods like Spearman's rank correlation, which could be used to determine whether or not monotonic relationships exist that were not adequately captured in the Pearson correlation. 

Future research that could expand the scope of our analysis might involve incorporating additional patient experience and clinical outcome measures that were not included in this project. For example, examining measures that are related to hospital cleanliness, communication about medications, and hospital readmission rates could provide further insight into specific aspects of patient experience and how they relate to clinical outcomes. In addition to that, collecting CMS data across multiple years could allow for a longitudinal analysis of changes in patient experience and clinical outcomes over time, which could help determine whether the relationships observed in our analysis remain consistent across different reporting periods and whether improvements in one  are associated with improvements in the other.

Lastly, future work could focus on maintaining and updating the integrated dataset as CMS releases new data. The documentation and reproducible workflows developed during this project help provide a foundation for future researchers to build upon our work without having to repeat the entire data curation process. Future improvements could include automating the acquisition of updated datasets, implementing additional data quality checks, and maintaining documentation of changes, including those regarding dataset structures, variable definitions, and reporting periods. These improvements could help ensure that the integrated dataset remains reliable, relevant, and accessible for future use.


## Challenges

The first challenge we encountered throughout the project came from the data acquisition and preservation process. The CMS datasets are periodically updated, which means that each new version could produce different analytical results. This meant we needed to preserve the specific versions of the datasets used in our research, which are stored in the [data/raw/](data/raw/) folder and are referenced through a [fixed repository commit](https://github.com/davidp7-2/Team-Cache-Money-IS477/tree/ef5801585b8f106445c7cd9fbf8560a29a7ef623) for acquisition. We implemented SHA-256 checksums through our [data acquisition workflow](scripts/run_workflow_1.py) to verify data integrity before continuing with data cleaning, integration, and analysis. The HCAHPS dataset also required reducing the original dataset to the relevant measures to comply with GitHub's 50 MB threshold. However, we ensured relevant measures were retained and that the [dataset reduction process](scripts/preprocessing/reduce_hcahps_data.py) was reproducible.

Another obstacle faced in our analysis was missing data within selected hospital measures. Many hospitals did not have scored available for every measure. The missing values encountered could have arisen from many factors such as insufficient reporting, hospital eligibility, or simply unavailable observations. If we were to replace the missing values with 0 it would incorrectly imply that a hospital received a score of zero. If we removed missing data, it would substantially reduce our sample, which could introduce selection biases. We decided to preserve the missing observations and evaluated the data on availability when conducting individual comparisons. Although our [integrated dataset](data/integrated/integrated_hospitals.csv) contained 5,419 hospitals, only 651 had complete observations across all 31 measures, as documented in our [Data Quality Assessment](docs/data_quality_assessment.md).

The structure of the datasets also presented issues during integration. The Hospital General Information dataset contained one record per hospital, while the HCAHPS and Complications and Deaths datasets contained multiple records per hospital, each representing different measures. Directly joining datasets would produce duplicate hospitals, which would potentially distort our analysis, and create an unorganized dataset. DuckDB allowed us to transform the datasets from long to wide format through our [integration script](scripts/integration/integrated_hospitals.py), maintaining one record per hospital with separate columns for each of the 31 measures used in our analysis. Left joins preserved the original hospital population, and we verified the final integrated dataset contained no duplicate facility IDs.

A significant challenge faced in our analysis was its limitation. Patient experience and clinical outcome measures use different measurement scales, which makes it difficult for a direct comparison. Reporting periods also differed across individual CMS measures which further hindered direct comparisons. Hospitals also differ in size and ownership, patient populations and medical complexity, which may explain the differences in reporting by hospitals. Another limitation is that correlation does not establish that better patient experiences cause improved clinical ourcomes.

The last challenge we faced was with our workflow automation and reproducibility. Our project used both Python and OpenRefine, creating an additional challenge for end-to-end reproducibility. OpenRefine introduces a manual transition between automated stages. We addressed this by separating the pipeline into [two automated workflows](scripts/), preserving OpenRefine's [operation histories as JSON recipes](openrefine/), and documenting the required cleaning and export procedures needed to reproduce our analysis. We ensured to declare software dependencies and package versions needed for reproducibility and conducted fresh-clone testing and compared regenerated outputs with the original project outcomes.

## Reproducibility

### 1. System Requirements

The project utilizes Python, DuckDB, and OpenRefine to perform data acquisitions, cleaning, integration, profiling, and analysis. All required Python package dependencies and their corresponding versions are specified in the [requirements.txt](requirements.txt) file located in the root directory of the repository.

The following software and packages are required to reproduce our analysis:

| Software/Package | Version |
| -----------------| --------|
| [OpenRefine](https://openrefine.org/) | 3.10.0 |
| [pandas](https://pandas.pydata.org/) | 2.2.3 |
| [matplotlib](https://matplotlib.org/) | 3.10.0 |
| [scipy](https://scipy.org/) | 1.16.3 |
| [DuckDB](https://duckdb.org/) | 1.3.2 |

[Git](https://git-scm.com/downloads) and [Python](https://www.python.org/downloads/) must also be installed. An internet connection is required for cloning the repository, installing the software dependencies, and acquiring the input datasets.

### 2. Repository Setup

To reproduce the analysis, users must first clone the [project repository](https://github.com/davidp7-2/Team-Cache-Money-IS477.git) and check out the `final-project` release to ensure the correct version of the project is being reproduced.

```bash
git clone https://github.com/davidp7-2/Team-Cache-Money-IS477.git
cd Team-Cache-Money-IS477
git checkout final-project
```

To avoid potential conflicts with previously installed Python packages, users are encouraged to create a virtual environment.

```bash
python -m venv .venv
```

Activate the virtual environment using the appropriate command for your operating system.

**Windows (Command Prompt):**

```cmd
.venv\Scripts\activate
```

**macOS/Linux:**

```bash
source .venv/bin/activate
```

Install all required Python dependencies:

```bash
python -m pip install -r requirements.txt
```

All subsequent Python commands should be executed from the root of the repository. The project utilizes relative file paths, eliminating the need to manually modify scripts or directory references.

### 3. Data Acquisition and Preservation

The three original input datasets were obtained from the Centers for Medicare & Medicaid Services (CMS).

- [Hospital General Information](https://data.cms.gov/provider-data/dataset/xubh-q36u)
- [HCAHPS Patient Survey](https://data.cms.gov/provider-data/dataset/dgck-syfz)
- [Complications and Deaths](https://data.cms.gov/provider-data/dataset/ynj2-r877)

All three original input datasets are preserved within the GitHub repository in the [data/raw/](data/raw/) directory. The original HCAHPS dataset is stored in a compressed ZIP format to comply with the assignment's 50 MB file-size threshold. Therefore, external Box storage and additional access permission are not required.

The [data acquisition script](scripts/acquisitions/download_raw_data.py) references a [fixed GitHub commit](https://github.com/davidp7-2/Team-Cache-Money-IS477/tree/ef5801585b8f106445c7cd9fbf8560a29a7ef623) containing the preserved versions of the datasets used in our analysis.

Referencing a fixed commit ensures that subsequent updates to the CMS datasets do not alter the input data being used to reproduce our results.

SHA-256 checksums are used to verify the integrity of the acquired datasets before further processing. The original HCAHPS dataset is subsequently reduced through a Python script to retain the measures relevant to our research question. This reduction is automated and does not require manual modifications.

Additional details regarding data sources, acquisition procedures, and integrity verification are available in our [Data Acquisition Documentation](docs/data_acquisition.md).

### 4. Execute Workflow 1: Data Acquisition and Pre-Integration Profiling

The first automated workflow performs data acquisition, integrity verification, and data preparation, and pre-integration profiling.

To execute the first workflow, run the following command from the root directory of the repository:

```bash
python scripts/run_workflow_1.py
```

The first workflow coordinates the individual Python scripts responsible for retrieving the original datasets, verifying their SHA-256 checksums, reducing the HCAHPS dataset, and profiling the input data.

The first automated workflow is orchestrated by [run_workflow_1.py](scripts/run_workflow_1.py), which executes the following scripts in sequence:

| Script | Purpose |
|--------|---------|
| [download_raw_data.py](scripts/acquisitions/download_raw_data.py) | Retrieves missing original datasets from a preserved GitHub commit and verifies their integrity. |
| [acquire_hospital_data.py](scripts/acquisitions/acquire_hospital_data.py) | Verifies the Hospital General Information dataset. |
| [acquire_hcahps_data.py](scripts/acquisitions/acquire_hcahps_data.py) | Verifies the original HCAHPS ZIP archive. |
| [acquire_complications_data.py](scripts/acquisitions/acquire_complications_data.py) | Verifies the Complications and Deaths dataset. |
| [reduce_hcahps_data.py](scripts/preprocessing/reduce_hcahps_data.py) | Reduces the HCAHPS dataset to relevant measures and variables. |
| [profile_raw_data.py](scripts/preprocessing/profile_raw_data.py) | Performs pre-integration data profiling. |

Upon successful execution, the datasets will be prepared for the OpenRefine cleaning stage.

The following dataset dimensions are expected before cleaning:

| Dataset | Rows | Columns |
|---------|-----:|--------:|
| [Hospital General Information](data/raw/Hospital_General_Information.csv) | 5,419 | 38 |
| [Reduced HCAHPS Patient Survey](data/raw/HCAHPS_Patient_Survey_Reduced.csv) | 52,657 | 11 |
| [Complications and Deaths](data/raw/Complications_and_Deaths-Hospital.csv) | 95,740 | 18 |

All three original input files should successfully pass the SHA-256 integrity verification before proceeding to the next stage.

### 5. Reproduce Data Cleaning in OpenRefine

Following the successful execution of Workflow 1, the three datasets must be cleaned using [OpenRefine](https://openrefine.org/).

Since OpenRefine requires manual interaction, the project includes JSON operation histories that preserve the cleaning transformations applied to each dataset. The recipes are available in the [openrefine/](openrefine/) directory.

#### Input Datasets

The following files must be imported separately into OpenRefine after successfully executing Workflow 1.

| Dataset | Input File |
|---------|------------|
| Hospital General Information | [Hospital_General_Information.csv](data/raw/Hospital_General_Information.csv) |
| HCAHPS Patient Survey | [HCAHPS_Patient_Survey_Reduced.csv](data/raw/HCAHPS_Patient_Survey_Reduced.csv) |
| Complications and Deaths | [Complications_and_Deaths-Hospital.csv](data/raw/Complications_and_Deaths-Hospital.csv) |

#### OpenRefine Cleaning Recipes

| Dataset | JSON Cleaning Recipe |
| ------- | -------------------- |
| Hospital General Information | [hospital_general_cleaning.json](openrefine/hospital_general_cleaning.json) |
| HCAHPS Patient Survey | [HCAHPS-Survey-Cleaning.json](openrefine/HCAHPS-Survey-Cleaning.json) |
| Complications and Deaths | [Complications-Deaths-Cleaning.json](openrefine/Complications-Deaths-Cleaning.json) |

#### OpenRefine Cleaning Instructions

The following procedure must be completed separately for each of the three datasets.

1. Launch OpenRefine
2. Select **Create Project**.
3. Select **This Computer** and upload the corresponding input CSV file.
4. Select **Next** to preview the dataset.
5. Ensure the file is parsed as a comma-separated CSV and the first row is interpreted as column headers.
6. Disable **Parse cell text into numbers, dates, ...** to prevent automatic conversion of identifiers and preserve leading zeros in Facility IDs.
7. Select **Create Project**.
8. Navigate to the **Undo / Redo** tab.
9. Select **Apply**.
10. Open the corresponding JSON cleaning recipe using a text editor.
11. Copy and paste the entire contents of the JSON recipe into the operation application window.
12. Select **Perform Operations** to reproduce the cleaning transformations.
13. Select **Export** in the upper-right corner of OpenRefine.
14. Select **Comma-separated value (CSV)**.
15. Rename the exported dataset according to the filenames specified below and save it in the `data/csv/` directory, replacing the existing cleaned dataset.
16. Repeat this procedure for the remaining two datasets.

No additional manual cleaning transformations are required. The saved JSON operation histories document the cleaning operations performed during the original analysis.

#### Expected Cleaned Datasets

The following cleaned datasets must be saved in the [data/csv/](data/csv/) directory.

| Output Filename | Rows | Columns |
|-----------------|-----:|--------:|
| [Hospital-General-Information-Cleaned.csv](data/csv/Hospital-General-Information-Cleaned.csv) | 5,419 | 9 |
| [HCAHPS-Survey-Cleaned.csv](data/csv/HCAHPS-Survey-Cleaned.csv) | 52,657 | 10 |
| [Complications-Deaths-Cleaned.csv](data/csv/Complications-Deaths-Cleaned.csv) | 95,740 | 18 |

Before executing Workflow 2, the cleaned datasets should be located in the following directory structure:

```text
data/
└── csv/
    ├── Hospital-General-Information-Cleaned.csv
    ├── HCAHPS-Survey-Cleaned.csv
    └── Complications-Deaths-Cleaned.csv
```

The cleaned datasets are also included in the repository for transparency and comparison with independently reproduced cleaning results.

### 6. Execute Workflow 2: Integration and Analysis

Following the completion of the OpenRefine cleaning process, users can execute the second automated workflow by running the following command from the root directory of the repository:

```bash
python scripts/run_workflow_2.py
```

The second automated workflow is orchestrated by [run_workflow_2.py](scripts/run_workflow_2.py), which executes the following scripts in sequence:

| Script | Purpose |
|--------|---------|
| [integrated_hospitals.py](scripts/integration/integrated_hospitals.py) | Transforms and integrates the three cleaned datasets using Facility ID. |
| [profile_integrated_data.py](scripts/integration/profile_integrated_data.py) | Evaluates the structure, completeness, and quality of the integrated dataset. |
| [analyze_hospitals.py](scripts/analysis/analyze_hospitals.py) | Performs statistical analysis and generates analytical tables and visualizations. |

DuckDB is used to transform the HCAHPS and Complications and Deaths datasets from long to wide format before integrating them with the Hospital General Information dataset through left joins using Facility ID.

The integrated dataset is saved as [integrated_hospitals.csv](data/integrated/integrated_hospitals.csv).

The analytical tables and visualizations are automatically generated and saved within the [outputs/](outputs/) directory.

No additional manual intervention or modification of the Python scripts is required during this stage.

### 7. Verify the Reproduced Results

Following the successful execution of both automated workflows and the OpenRefine cleaning procedure, users should verify that the integrated dataset and analytical outputs are consistent with the results included in the repository.

#### Integrated Dataset Validation

The following results are expected for the integrated hospital dataset:

| Validation Metric | Expected Result |
|-------------------|----------------:|
| Total hospital records | 5,419 |
| Total columns | 40 |
| Unique Facility IDs | 5,419 |
| Duplicate Facility IDs | 0 |
| Missing Facility IDs | 0 |
| Hospitals with at least one HCAHPS score | 3,181 |
| Hospitals with at least one clinical outcome score | 4,289 |
| Hospitals with both types of scores | 3,149 |
| Hospitals with complete observations across all 31 measures | 651 |

These validation metrics provide evidence that the integration process preserved the original hospital population and successfully linked the complementary datasets without introducing duplicate hospital records.

#### Analytical Output Verification

Successful execution of Workflow 2 should regenerate the following integrated dataset, visualizations, and analytical tables:

```text
data/
└── integrated/
    └─ integrated_hospitals.csv

outputs/
├── figures/
│   ├── correlation_heatmap.png
│   ├── nurse_vs_pneumonia.png
│   ├── nurse_vs_heart_failure.png
│   └── rating_vs_psi90.png
└── tables/
    ├── descriptive_statistics.csv
    ├── variable_availability.csv
    ├── psi90_sensitivity.csv
    └── correlation_results.csv
```


#### Analytical Visualizations

| Visualization | Output File |
|---------------|-------------|
| Correlation heatmap | [correlation_heatmap.png](outputs/figures/correlation_heatmap.png) |
| Nurse communication and pneumonia mortality | [nurse_vs_pneumonia.png](outputs/figures/nurse_vs_pneumonia.png) |
| Nurse communication and heart failure mortality | [nurse_vs_heart_failure.png](outputs/figures/nurse_vs_heart_failure.png) |
| Patient rating and PSI 90 | [rating_vs_psi90.png](outputs/figures/rating_vs_psi90.png) |

#### Analytical Tables

| Table | Output File |
|-------|-------------|
| Descriptive statistics | [descriptive_statistics.csv](outputs/tables/descriptive_statistics.csv) |
| Variable availability | [variable_availability.csv](outputs/tables/variable_availability.csv) |
| PSI 90 sensitivity analysis | [psi90_sensitivity.csv](outputs/tables/psi90_sensitivity.csv) |
| Correlation results | [correlation_results.csv](outputs/tables/correlation_results.csv) |

The original analytical outputs are included in the GitHub repository, allowing users to compare their independently regenerated results with the results presented in our report.

### 8. Reproducibility Testing

To evaluate the reproducibility of our project, we conducted testing using a freshly cloned copy of the GitHub repository in [Google Colab](https://colab.research.google.com/). This environment was used to simulate an independent user executing the project outside of our original development environment.

We verified the integrity of the original input datasets using SHA-256 checksums, confirmed the reproducibility of the HCAHPS data reduction process, checked the dimensions of the cleaned datasets, and compared regenerated analytical outputs with the original repository artifacts.

The following results were obtained during reproducibility testing:

| Validation Test | Result |
|-----------------|--------|
| SHA-256 verification of all three original input files | PASS |
| Reduced HCAHPS dataset dimensions | PASS |
| Reduced HCAHPS dataset content comparison | PASS |
| Dimensions of all three cleaned datasets | PASS |
| Integrated dataset regeneration | PASS |
| Regeneration of descriptive statistics | PASS |
| Regeneration of variable availability results | PASS |
| Regeneration of PSI 90 sensitivity analysis | PASS |
| Regeneration of correlation results | PASS |
| Regeneration of all four visualizations | PASS |
| Facility ID uniqueness and completeness | PASS |

The integrated dataset and all eight analytical outputs successfully passed the output regeneration checks. These results provide evidence that the automated components of the workflow can reproduce the original project results outside of the initial development environment.

The manual OpenRefine cleaning process is documented separately through the saved JSON operation histories and cleaning instructions.

### 9. Supporting Documentation, Metadata, and Licensing

To promote reproducibility, transparency, and reuse, the GitHub repository includes the necessary input datasets, Python scripts, automated workflows, cleaning recipes, intermediate datasets, and final analytical outputs.

| Repository Artifact | Purpose |
|---------------------|---------|
| [README.md](README.md) | Project documentation and reproduction instructions. |
| [requirements.txt](requirements.txt) | Python dependencies and package versions. |
| [Raw Input Data](data/raw/) | Preserved versions of the original input datasets. |
| [Python Scripts](scripts/) | Data acquisition, processing, integration, profiling, and analysis. |
| [OpenRefine Recipes](openrefine/) | Reproducible data cleaning operations. |
| [Cleaned Datasets](data/csv/) | Cleaned datasets used during integration. |
| [Integrated Dataset](data/integrated/) | Final hospital-level integrated dataset. |
| [Analytical Outputs](outputs/) | Final analytical tables and visualizations. |
| [LICENSE](LICENSE) | MIT License for project software. |
| [data_license.md](docs/data_license.md) | Data licensing and redistribution documentation. |
| [Data Acquisition Documentation](docs/data_acquisition.md) | Data sources, acquisition procedures, and integrity verification. |
| [Data Quality Assessment](docs/data_quality_assessment.md) | Pre-integration and post-integration quality assessments. |
| [Data Cleaning Documentation](docs/data_cleaning.md) | Cleaning operations and their justification. |
| [Data Integration Documentation](docs/data_integration.md) | Integration methodology and validation. |
| [Storage and Organization](docs/storage_organization.md) | Repository structure and storage strategy. |
| [Data Dictionary](docs/data_dictionary.md) | Variable definitions and data types. |
| [Machine-Readable Metadata](docs/metadata.json) | Schema.org Dataset metadata. |
| [Workflow 1](scripts/run_workflow_1.py) | Automated acquisition and pre-integration profiling. |
| [Workflow 2](scripts/run_workflow_2.py) | Automated integration, profiling, and analysis. |

A data dictionary is included in the repository to describe the variables contained in the integrated dataset and support the interpretation of our analytical results.

Machine-readable descriptive metadata is provided in JSON-LD format using the [Schema.org Dataset](https://schema.org/Dataset) standard. The metadata was validated using the [Schema.org Validator](https://validator.schema.org/), producing zero errors and zero warnings.

The software developed as part of this project is distributed under the [MIT License](https://opensource.org/license/mit), while data licensing information is documented separately in `data_license.md` under [CC0](https://creativecommons.org/publicdomain/zero/1.0/). References to the original CMS datasets and software tools are also provided to ensure appropriate attribution.

Together, these artifacts support the reproducibility, transparency, accessibility, and reuse of our project.

## References

### Data Sources

- Centers for Medicare & Medicaid Services (CMS). (n.d.). *Hospital General Information*. Provider Data Catalog. https://data.cms.gov/provider-data/dataset/xubh-q36u

- Centers for Medicare & Medicaid Services (CMS). (n.d.). *HCAHPS Patient Survey*. Provider Data Catalog. https://data.cms.gov/provider-data/dataset/dgck-syfz

- Centers for Medicare & Medicaid Services (CMS). (n.d.). *Complications and Deaths - Hospital*. Provider Data Catalog. https://data.cms.gov/provider-data/dataset/ynj2-r877

- Centers for Medicare & Medicaid Services (CMS). (n.d.). *Hospital Data Documentation*. https://data.cms.gov/provider-data/topics/hospitals/about-data/

### Software and Tools

- Python Software Foundation. (n.d.). *Python* [Computer software]. https://www.python.org/

- The pandas development team. (n.d.). *pandas* (Version 2.2.3) [Computer software]. https://pandas.pydata.org/

- Matplotlib Development Team. (n.d.). *Matplotlib* (Version 3.10.0) [Computer software]. https://matplotlib.org/

- SciPy Developers. (n.d.). *SciPy* (Version 1.16.3) [Computer software]. https://scipy.org/

- DuckDB. (n.d.). *DuckDB* (Version 1.3.2) [Computer software]. https://duckdb.org/

- OpenRefine. (n.d.). *OpenRefine* (Version 3.10.0) [Computer software]. https://openrefine.org/

- Google. (n.d.). *Google Colaboratory*. https://colab.research.google.com/

- Git. (n.d.). *Git* [Computer software]. https://git-scm.com/

- GitHub. (n.d.). *GitHub*. https://github.com/

- Project Jupyter. (n.d.). *Jupyter Notebook* [Computer software]. https://jupyter.org/

- Waskom, M. L. (2021). *seaborn: Statistical data visualization*. Journal of Open Source Software, 6(60), 3021. https://doi.org/10.21105/joss.03021

### Data Management and Methodology

- U.S. Geological Survey (USGS). (n.d.). *Data Lifecycle: USGS Science Data Lifecycle Model*. https://www.usgs.gov/data-management/data-lifecycle

### Metadata and Licensing

- Schema.org. (n.d.). *Dataset*. https://schema.org/Dataset

- Schema.org. (n.d.). *Schema.org Validator*. https://validator.schema.org/

- Creative Commons. (n.d.). *CC0 1.0 Universal Public Domain Dedication*. https://creativecommons.org/publicdomain/zero/1.0/

- Open Source Initiative. (n.d.). *The MIT License*. https://opensource.org/license/mit
