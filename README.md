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