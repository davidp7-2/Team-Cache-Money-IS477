# Cache Money Data Science Project

## Overview

This repository contains the code, datasets or data references, documentation, and analysis for our IS477 course project.

## Team

Team Member 1: David Podczerwinski

Team Member 2: John Lewis

Team Member 3: Eshan Patel

Team Member 4: Elle Crisostomo

## Repository Structure

ProjectPlan.md - Project objective, research questions, datasets, timeline, and constraints.

data/raw/ - Original datasets

data/processed/ - Cleaned and integrated datasets

notebooks/ - Jupyter notebooks for data preparation and analysis

outputs/ - Charts, tables, and analysis results

## HCAHPS Patient Survey Dataset

Source: https://data.cms.gov/provider-data/dataset/dgck-syfz 

The original dataset was reduced to include measure ending in LINEAR_SCORE and selected columns that are relevant towards our project. This subset retains the most important columns while reducing the file size for easier storage and sharing on GitHub. The original dataset is stored locally.

## Summary

The quality of a hospital is often determined by clinical outcomes such as complication rates and mortality. However, these measures do not fully capture a patient's experience. The communication of doctors and nurses with patients, for instance, can greatly affect how care is perceived by a patient. This project examines whether hospitals with higher patient experience scores also tend to have lower complication rates and mortality measures. The main research question was: Is there an association between hospital patient experience scores and reported complication and mortality measures across U.S. hospitals? Additional questions analyzed whether these relationships changed alongside the patient experience measure or clinical outcome being considered.

The analysis used three datasets published by the Centers for Medicare and Medicaid Services (CMS). Hospital General Information has basic information about each hospital including location, ownership, type, and overall rating. The HCAHPS Patient Survey contains measures of patient experience with a particular emphasis on nurse communication, doctor communication, and overall hospital ratings. The Complications and Deaths dataset includes metrics related to patient safety, complications, and mortality. The use of these sources made it possible to compare how patients rated their care with the clinical outcomes that hospitals report.

Before the analysis, the datasets were reviewed, cleaned and combined with Python, OpenRefine, and DuckDB. Facility ID acted as the common identifier across the three sources. The HCAHPS and Complications and Deaths dataset contained multiple records for each hospital, so their measures were reorganized and combined to create one entry per hospital. The final dataset contained 5,419 hospitals and 40 columns with each hospital appearing once. Missing values were left as they originally appeared in the source data rather than being estimated. As a result, the number of hospitals included in each comparison was dependent on how much information was available for each measure.

The three patient experience measures were compared with seven clinical outcomes: 30-day mortality rates for pneumonia, heart failure, COPD, the PSI 90 patient safety composite, pressure ulcers, fall-associated fractures, and complications following hip or knee replacement. Descriptive statistics and Pearson correlations were used to examine data, and scatterplots and a correlation heatmap helped to show the direction and strength of relationships. Depending on which measures were being compared, the number of hospitals in each correlation ranged from 1,642 to 2,974.

The results showed that there were weak relationships between patient experience and clinical outcomes. Of the 21 correlations calculated, thirteen were negative and eight were positive. Eight were statistically significant at the 0.05 level, although none showed a strong relationship. Nurse and doctor communication scores were mainly correlated with 30-day heart failure mortality (0.140 and 0.110) which was different than the team's original expectations. Overall, the patient ratings had negative correlations to six of the seven clinical measures. The largest negative relationships were with pneumonia mortality and the PSI 90 composite which were both at approximately -0.093.

The team conducted a sensitivity analysis to see whether the highest PSI 90 value (3.87) may have affected the results. After removing this observation, the three related correlation coefficients each changed minimally (<0.01) suggesting that the observation minimally affected the overall findings. 

Overall, the results didn't provide strong support that hospitals with higher patient experience scores consistently provided better clinical outcomes. While some relationships were statistically significant, the overall strength was limited. The analysis also looked at associations, not cause and effect. Missing data and differences in reporting periods acted as limitations. Ultimately, these findings suggest that patient experience scores alone may not be reliable indicators of a hospital's clinical outcomes.

## Data profile

## Data quality

The three datasets were obtained from the Centers for Medicare & Medicaid Services (CMS). They were evaluated across four dimensions: accuracy, completeness, timeliness, and consistency. These assessments were done both before and after data integration to assess the potential limitations and determine whether the datasets were fit for analysis. This was also done to ensure that the integrity of the original data was preserved. 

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

### Hospital General Information

The Hospital General Information dataset contained 5,419 records and 38 columns. It was well-structured and required few changes. The primary goal was to standardize missing values and remove information irrelevant to the research questions or integration process.

The dataset was cleaned using OpenRefine. First, "Not Available" entries in the Hospital Overall Rating column were converted to null values allowing missing ratings to be recognized as unavailable instead of being treated like data. These values were then converted into numeric values, easing later analysis.

Next, 29 unnecessary columns were removed leaving 9 relevant variables: Facility ID, Facility Name, Address, City/Town, State, ZIP Code, Hospital Type, Hospital Ownership, and Hospital Overall Rating. These fields provided necessary information about the hospital and reduced the size of the dataset. All 5,419 hospital records were retained including those without an Overall Rating. Facility IDs were kept as a six-character text value to preserve leading zeros, and ZIP codes were checked to ensure they contained 5 digits. 

### HCAHPS Patient Survey

The original HCAHPS dataset contained 512,209 records and 22 columns. The research was focused on patient experience scores rather than individual survey responses, so the data was first reduced using a Python script. The script retained only records with Measure IDs ending in "_LINEAR_SCORE" which resulted in 52,657 records covering 4,787 hospitals. Eleven relevant columns were retained. This reduced the dataset to information relevant to the research questions and made the dataset easier to store and process.

The reduced dataset was then cleaned using OpenRefine. First, "Not Available" entries in the HCAHPS Linear Mean Value column were converted to null values, and available scores were converted into numeric values. This process was also applied to Number of Completed Surveys so that survey counts could be used in later analysis. The Start Date and End Date columns were converted from text into standardized ISO 8601 dates which made reporting periods easier to compare. Patient Survey Star Rating was removed because every entry was marked as "Not Applicable" and would not contribute toward the analysis. 

The final cleaned dataset contained 52,657 records and 10 columns. All hospital records were preserved, including those without available patient experience scores. Missing scores were not estimated because CMS provides footnotes with an explanation for the missing score. This column was preserved.

### Complications and Deaths

The Complications and Deaths dataset contained 95,790 records and 18 columns. It included multiple records for each hospital because each record represents a different clinical measure. All records and columns were retained because they contained information relevant to hospital outcomes.

OpenRefine was used for several formatting changes. Firstly, Facility IDs and ZIP codes were converted into text to preserve the original formatting, and leading and trailing spaces were removed. The Compared to National column contained variations of wording for with the same meaning (i.e. "Better Than the National Value" vs "Better Than the National Rate"). These descriptions were standardized for identical meanings. The Denominator, Score, Lower Estimate, and Higher Estimate columns were converted into numeric values to simplify later analysis. Entries that couldn't be converted were made null to prevent missing information being treated as actual results. Start Date and End Date were also converted to ISO 8601 dates to standardized with the HCAHPS dataset. 

All 95,790 records and 18 columns were preserved. Missing Score values were not estimated or replaced in order to prevent inaccurate information.

### Data Integration

After cleaning, the three datasets were combined using Python and DuckDB SQL. Facility ID acted as the common identifier across the sources.

Because the HCAHPS and Complications and Deaths datasets contained multiple records per hospital, they needed to be reorganized. SQL PIVOT was used to convert each of the individual patient experiences and clinical outcome measures into different columns for each hospital. This created one record per hospital. The transformed datasets were then joined to Hospital General Information using LEFT JOIN. Hospital General Information acted as the primary dataset which ensured that all 5,419 original entries remained in the final integrated dataset even if patient experience or clinical outcome scores were not available for a particular hospital.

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

The first challenge we encountered throughout the project came from the data acquisition and preservation process. The CMS datasets are periodically updated, which means that each new version could produce different analytical results. This meant we needed to preserve the specific versions of the datasets used in our research, which are stored in the `data/raw` folder and are referenced in a fixed repository commit for acquisition. We implemented SHA-256 checksums to verify the data integrity before continuing with data cleaning, integration, and analysis. The HCAHPS dataset also required reducing the original dataset to the relevant measures to comply with GitHub's 50 MB threshold. However, we ensured relevant measures were retained and the dataset was reproducible.

Another obstacle faced in our analysis was missing data within selected hospital measures. Many hospitals did not have scored available for every measure. The missing values encountered could have arisen from many factors such as insufficient reporting, hospital eligibility, or simply unavailable observations. If we were to replace the missing values with 0 it would incorrectly imply that a hospital received a score of zero. If we removed missing data, it would substantially reduce our sample, which could introduce selection biases. We decided to preserve the missing observations and evaluated the data on availability when conducting individual comparisons. Although our integrated dataset contained 5,419 hospitals, only 651 had complete observations across all 31 measures.

The structure of the datasets also presented issues during integration. The Hospital General Information dataset contained one record per hospital, while the HCAHPS and Complications and Deaths datasets contained multiple records per hospital, each representing different measures. Directly joining datasets would produce duplicate hospitals, which would potentially distort our analysis, and create an unorganized dataset. DuckDB allowed us to transform the datasets from a long to wide format to maintain one hospital per all 31 key measures used in our analysis. Left joins preserved the original hospital population, and we verified the final integrated dataset contained no duplicate facility IDs.

A significant challenge faced in our analysis was its limitation. Patient experience and clinical outcome measures use different measurement scales, which makes it difficult for a direct comparison. Reporting periods also differed across individual CMS measures which further hindered direct comparisons. Hospitals also differ in size and ownership, patient populations and medical complexity, which may explain the differences in reporting by hospitals. Another limitation is that correlation does not establish that better patient experiences cause improved clinical ourcomes.

The last challenge we faced was with our workflow automation and reproducibility. Our project used both Python and OpenRefine, creating an additional challenge for end-to-end reproducibility. OpenRefine introduces a manual transition between automated stages. We addressed this by separating the pipeline into two automated workflows, preserving OpenRefine's operation histories as JSON recipes, and documenting the required cleaning and export procedures needed to reproduce our analysis. We ensured to declare software dependencies and package versions needed for reproducibility and conducted fresh-clone testing and compared regenerated outputs with the original project outcomes.
