import subprocess
import sys

scripts = [
    "scripts/acquisitions/download_raw_data.py",
    "scripts/acquisitions/acquire_hospital_data.py",
    "scripts/acquisitions/acquire_hcahps_data.py",
    "scripts/acquisitions/acquire_complications_data.py",
    "scripts/preprocessing/reduce_hcahps_data.py",
    "scripts/preprocessing/profile_raw_data.py"
]

for script in scripts:
    print("\nRunning:", script, flush=True)
    subprocess.run([sys.executable, script], check=True)

print("\nWorkflow 1 completed successfully.")
print("Datasets are ready for OpenRefine cleaning.")
