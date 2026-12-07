import pandas as pd
import matplotlib.pyplot as plt
import os
from scipy.stats import pearsonr

# loading dataset
df = pd.read_csv("data/integrated/integrated_hospitals.csv")

# creating output folders
os.makedirs('outputs/figures', exist_ok = True)
os.makedirs('outputs/tables', exist_ok = True)

# examine & save availability of all the variables
availability = pd.DataFrame({
    "Available": df.notna().sum(),
    "Missing": df.isna().sum(),
    "Missing Percentage": df.isna().mean() * 100
})
availability.round(3).to_csv(
    "outputs/tables/variable_availability.csv"
)

# patient experience variables
experience = [
    "H_COMP_1_LINEAR_SCORE",
    "H_COMP_2_LINEAR_SCORE",
    "H_HSP_RATING_LINEAR_SCORE"
]

# clinical outcome variables
outcomes = [
    "MORT_30_PN",
    "MORT_30_HF",
    "MORT_30_COPD",
    "PSI_90",
    "PSI_03",
    "PSI_08",
    "COMP_HIP_KNEE"
]

# combining chosen variables
columns = experience + outcomes

# calculating descriptive statistics & missing values
summary = df[columns].describe().T
summary['missing'] = df[columns].isna().sum()
summary['missing_pct'] = df[columns].isna().mean() * 100
summary = summary.round(3)

# save decriptive statistics
summary.to_csv('outputs/tables/descriptive_statistics.csv')
print("Descriptive statistics saved successfully.")

# correlation analysis
results = []
for x in experience:
    for y in outcomes:
        paired = df[[x, y]].dropna()
        r, p = pearsonr(paired[x], paired[y])
        results.append({
            "Patient Experience": x,
            "Clinical Outcome": y,
            "Sample Size": len(paired),
            "Correlation": r,
            "P-value": p
        })

# converting results to a dataframe & saving results
correlations = pd.DataFrame(results)
print(correlations.to_string(index=False))
correlations.to_csv(
    "outputs/tables/correlation_results.csv",
    index=False
)
print("Correlation results saved successfully.")

# Correlation Heatmap
correlation_matrix = correlations.pivot(
    index = "Patient Experience",
    columns = 'Clinical Outcome',
    values = "Correlation"
)
# keeping selected variable order
correlation_matrix = correlation_matrix.loc[
    experience, outcomes
]

plt.figure(figsize = (12,5))
plt.imshow(
    correlation_matrix,
    cmap = "coolwarm",
    vmin = -1,
    vmax = 1
)
cbar = plt.colorbar()
cbar.set_label("Pearson Correlation", rotation=270, labelpad=15)
plt.xticks(
    range(len(outcomes)),
    ["Pneumonia Mortality",
     'Heart Failure Mortality', 
     'COPD Mortality',
     'PSI 90',
     'Pressure Ulcers',
     'Fall-Associated Fractures',
     'Hip/Knee Complications'
     ],
     rotation = 30,
     ha = "right"
)
plt.yticks(
    range(len(experience)),
    ["Nurse Communication",
     "Doctor Communication",
     "Patient-Reported Rating"
     ]
)
# displaying correlation coefficiencts in each cell
for i in range(len(experience)):
    for j in range(len(outcomes)):
        plt.text(
            j,i,
            f"{correlation_matrix.iloc[i,j]:.3f}",
            ha = "center",
            va = "center"
        )

plt.title(
    "Correlations Between Patient Experience & Clinical Outcomes"
)
plt.tight_layout()
plt.savefig(
    "outputs/figures/correlation_heatmap.png",
    dpi = 300
)
plt.close()
print('Correlation heatmap saved successfully')

# Nurse Communication vs. Pneumonia Mortality 
plt.figure()
plt.scatter(
    df["H_COMP_1_LINEAR_SCORE"],
    df["MORT_30_PN"],
    alpha = 0.3
)
plt.title('Nurse Communication vs. Pneumonia Mortality')
plt.xlabel('Nurse Communication Linear Mean Score')
plt.ylabel('30-Day Pneumonia Mortality Rate (%)')
plt.tight_layout()
plt.savefig(
    'outputs/figures/nurse_vs_pneumonia.png',
    dpi = 300
)
plt.close()

# Nurse Communication vs. Heart Failure Mortality
plt.figure()
plt.scatter(
    df["H_COMP_1_LINEAR_SCORE"],
    df["MORT_30_HF"],
    alpha = 0.3
)
plt.title('Nurse Communication vs. Heart Failure Mortality')
plt.xlabel('Nurse Communication Linear Mean Score')
plt.ylabel('30-Day Heart Failure Mortality Rate (%)')
plt.tight_layout()
plt.savefig(
    'outputs/figures/nurse_vs_heart_failure.png',
    dpi = 300
)
plt.close()

# Patient-Reported Hospital Rating vs. PSI 90
plt.figure()
plt.scatter(
    df['H_HSP_RATING_LINEAR_SCORE'],
    df["PSI_90"],
    alpha = 0.3
)
plt.title('Patient-Reported Hospital Rating vs. PSI 90')
plt.xlabel('Hospital Rating Linear Mean Score')
plt.ylabel('PSI 90 Composite Score')
plt.tight_layout()
plt.savefig(
    "outputs/figures/rating_vs_psi90.png",
    dpi = 300
)
plt.close()

# PSI 90 outlier sensitivity analysis
# finding max value & caluclating correlation without extreme observation
psi_max = df['PSI_90'].max()

df_sensitivity = df[df['PSI_90'] != psi_max]
sensitivity_results = []
for x in experience:
    original = df[[x, 'PSI_90']].dropna()
    original_r, original_p = pearsonr(
        original[x], original['PSI_90']
    )
    reduced = df_sensitivity[[x, 'PSI_90']].dropna()
    reduced_r, reduced_p = pearsonr(
        reduced[x], reduced['PSI_90']
    )
    sensitivity_results.append({
        'Patient Experience': x,
        'Original Sample Size': len(original),
        'Reduced Sample Size': len(reduced),
        'Original Correlation': original_r,
        'Reduced Correlation': reduced_r,
        'Change in Correlation': reduced_r - original_r
    })

# converting results to dataframe & saving results
sensitivity = pd.DataFrame(sensitivity_results)
print(sensitivity.round(4).to_string(index = False))

sensitivity.to_csv(
    "outputs/tables/psi90_sensitivity.csv",
    index = False
)
print('Sensitivity analysis saved successfully')