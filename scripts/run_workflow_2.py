import subprocess
import sys

scripts = [
    "scripts/integration/integrated_hospitals.py",
    "scripts/integration/profile_integrated_data.py",
    "scripts/analysis/analyze_hospitals.py"
]

for script in scripts:
    print("\nRunning:", script, flush=True)
    subprocess.run([sys.executable, script], check=True)

print("\nWorkflow 2 completed successfully.")
print("Integrated data, tables, and figures have been generated.")
