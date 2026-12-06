import pandas as pd

hospital = pd.read_csv(
    "data/raw/Hospital_General_Information.csv", dtype=str
)

hcahps = pd.read_csv(
    "data/raw/HCAHPS_Patient_Survey_Reduced.csv", dtype=str
)

complications = pd.read_csv(
    "data/raw/Complications_and_Deaths-Hospital.csv", dtype=str
)

datasets = {
    "Hospital General Information": hospital,
    "HCAHPS Patient Survey": hcahps,
    "Complications and Deaths": complications
}

for name, df in datasets.items():
  print("\n" + "=" * 60)
  print(name)
  print("=" * 60)

  print("Rows:", len(df))
  print("Columns:", len(df.columns))
  print("Unique hospitals:", df["Facility ID"].nunique())

  print("\nCompleteness:")

  missing = df.replace(
      ["Not Available", "Not Applicable", ""], pd.NA
  ).isna().sum()

  print(pd.DataFrame({
      "Missing values": missing,
      "Missing percent": (missing / len(df) * 100).round(2)
  }))

  print("\nConsistency:")
  print("Facility ID lengths:")
  print(df["Facility ID"].str.len().value_counts())

  print("State abbreviation lengths:")
  print(df["State"].str.len().value_counts())

  print("Duplicate rows:", df.duplicated().sum())

  if "Start Date" in df.columns:
    print("\nTimeliness:")
    print(df[["Start Date", "End Date"]].drop_duplicates().to_string(index=False))

print("\nHOSPITAL RATING ACCURACY")

ratings = pd.to_numeric(
    hospital["Hospital overall rating"], errors="coerce"
)

print("Minimum rating:", ratings.min())
print("Maximum rating:", ratings.max())
print("Rating Distribution:")
print(ratings.value_counts().sort_index())

print("\nHCAHPS SCORE ACCURACY")

scores = pd.to_numeric(
    hcahps["HCAHPS Linear Mean Value"], errors="coerce"
)

print("Minimum score:", scores.min())
print("Maximum score:", scores.max())
print("Scores outside 0-100:",
      ((scores < 0) | (scores > 100)).sum())
print("\nCOMPLICATIONS SCORE ACCURACY")

complications["Numeric Score"] = pd.to_numeric(
    complications["Score"], errors="coerce"
)

print(complications.groupby("Measure ID")["Numeric Score"].agg(["count", "min", "max"]))

print("\nKEY UNIQUENESS")

print("Duplicate hospital IDs:",
      hospital.duplicated(["Facility ID"]).sum())

print("Duplicate HCAHPS keys:",
      hcahps.duplicated(["Facility ID", "HCAHPS Measure ID"]).sum())

print("Duplicate complications keys:",
      complications.duplicated(["Facility ID", "Measure ID"]).sum())

hospital_ids = set(hospital["Facility ID"].dropna())
hcahps_ids = set(hcahps["Facility ID"].dropna())
complication_ids = set(complications["Facility ID"].dropna())

print("\nINTEGRATION FEASIBILITY")

print("Hospital and HCAHPS matches:",
      len(hospital_ids & hcahps_ids))

print("Hospital and complications matches:",
      len(hospital_ids & complication_ids))

print("HCAHPS and complications matches:",
      len(hcahps_ids & complication_ids))

print("Hospitals present in all three datasets:",
      len(hospital_ids & hcahps_ids & complication_ids))

print("\nPre-integration profiling completed.")
