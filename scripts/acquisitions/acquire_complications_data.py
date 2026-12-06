"""Verify the integrity of the Complications and Deaths dataset."""

import hashlib
import sys
from pathlib import Path

file_path = Path("data/raw/Complications_and_Deaths-Hospital.csv")
checksum_path = Path("data/raw/Complications_and_Deaths-Hospital.sha256")

sha256_hash = hashlib.sha256()

with open(file_path, "rb") as file:
    for chunk in iter(lambda: file.read(4096), b""):
        sha256_hash.update(chunk)

checksum = sha256_hash.hexdigest()
expected = checksum_path.read_text().split()[0].lower()

print("Dataset:", file_path.name)
print("SHA256 Checksum:", checksum)
print("Expected:       ", expected)

if checksum != expected:
    print("File integrity check FAILED: checksum does not match.")
    sys.exit(1)

print("File integrity check passed.")
