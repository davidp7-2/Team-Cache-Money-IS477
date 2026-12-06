import pandas as pd

integrated = pd.read_csv(
    "data/integrated/integrated_hospitals.csv", dtype=str
)

hospital = pd.read_csv(
    "data/csv/Hospital-General-Information-Cleaned.csv", dtype=str
)

hcahps = pd.read_csv(
    "data/csv/HCAHPS-Survey-Cleaned.csv", dtype=str
)

complications = pd.read_csv(
    "data/csv/Complications-Deaths-Cleaned.csv", dtype=str
)

print("\nCONSISTENCY")
print("Integrated dimensions:", integrated.shape)
print("Unique hospitals:", integrated["Facility ID"].nunique())
print("Duplicate Facility IDs:",
      integrated["Facility ID"].duplicated().sum())

print("Facility ID lengths:")
print(integrated["Facility ID"].str.len().value_counts())

print("All primary hospital IDs retained:",
      set(hospital["Facility ID"]) == set(integrated["Facility ID"]))

print("\nCOMPLETENESS")

missing = integrated.isna().sum()

print(pd.DataFrame({
    "Missing values": missing,
    "Missing percent": (missing / len(integrated) * 100).round(2)
}))

hcahps_columns = hcahps["HCAHPS Measure ID"].unique().tolist()
complication_columns = complications["Measure ID"].unique().tolist()

has_hcahps = integrated[hcahps_columns].notna().any(axis=1)
has_complications = integrated[complication_columns].notna().any(axis=1)

print("\nHospitals with at least one HCAHPS score:",
      has_hcahps.sum())

print("Hospitals with at least one clinical score:",
      has_complications.sum())

print("Hospitals with both types of scores:",
      (has_hcahps & has_complications).sum())

print("Hospitals with all 31 measures available:",
      integrated[hcahps_columns + complication_columns]
      .notna().all(axis=1).sum())


print("\nACCURACY")

hospital_check = hospital.merge(
    integrated,
    on="Facility ID",
    suffixes=("_source", "_integrated")
)

source_ratings = pd.to_numeric(
    hospital_check["Hospital overall rating_source"]
)

integrated_ratings = pd.to_numeric(
    hospital_check["Hospital overall rating_integrated"]
)

print("Hospital ratings preserved:",
      source_ratings.equals(integrated_ratings))

hcahps_wide = hcahps.pivot(
    index="Facility ID",
    columns="HCAHPS Measure ID",
    values="HCAHPS Linear Mean Value"
)

complications_wide = complications.pivot(
    index="Facility ID",
    columns="Measure ID",
    values="Score"
)

integrated_indexed = integrated.set_index("Facility ID")

for name, source in [
    ("HCAHPS", hcahps_wide),
    ("Complications", complications_wide)
]:
    expected = source.reindex(integrated_indexed.index)
    actual = integrated_indexed[source.columns]

    expected = expected.apply(pd.to_numeric)
    actual = actual.apply(pd.to_numeric)

    print(name, "scores preserved:", expected.equals(actual))

print("\nIntegrated numeric ranges:")

numeric = integrated[
    ["Hospital overall rating"] +
    hcahps_columns +
    complication_columns
].apply(pd.to_numeric)

print(numeric.describe().T[["count", "min", "max"]])

print("\nTIMELINESS")

print("HCAHPS reporting period:")
print(hcahps[["Start Date", "End Date"]]
      .drop_duplicates().to_string(index=False))

print("\nComplications reporting periods:")
print(complications[["Start Date", "End Date"]]
      .drop_duplicates().to_string(index=False))

print("\nReporting dates are not retained in the integrated CSV.")
print("Source reporting periods partially overlap but differ.")

print("\nPost-integration profiling completed.")
