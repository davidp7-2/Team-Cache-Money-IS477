"""Retrieve preserved snapshots of the original CMS datasets."""

from pathlib import Path
from urllib.request import urlopen
import hashlib
import shutil

RAW_DIR = Path("data/raw")

BASE_URL = (
    "https://raw.githubusercontent.com/"
    "davidp7-2/Team-Cache-Money-IS477/"
    "ef5801585b8f106445c7cd9fbf8560a29a7ef623/data/raw/"
)

DATASETS = {
    "Hospital_General_Information.csv":
        "Hospital_General_Information.sha256",

    "HCAHPS_Patient_Survey.zip":
        "HCAHPS_Patient_Survey.sha256",

    "Complications_and_Deaths-Hospital.csv":
        "Complications_and_Deaths-Hospital.sha256"
}


def download_raw_data():

    RAW_DIR.mkdir(parents=True, exist_ok=True)

    for filename, checksum_file in DATASETS.items():

        file_path = RAW_DIR / filename

        if file_path.exists():
            print(f"Already available: {filename}")
            continue

        expected = (
            (RAW_DIR / checksum_file)
            .read_text().split()[0].lower()
        )

        url = BASE_URL + filename
        temporary_path = RAW_DIR / (filename + ".part")

        print(f"Downloading: {filename}")

        try:
            with urlopen(url, timeout=120) as response:
                with temporary_path.open("wb") as output:
                    shutil.copyfileobj(response, output)

            data = temporary_path.read_bytes()
            actual = hashlib.sha256(data).hexdigest()

            if (
                filename == "Hospital_General_Information.csv"
                and actual != expected
            ):
                restored = (
                    data.replace(b"\r\n", b"\n")
                    .replace(b"\n", b"\r\n")
                )

                if hashlib.sha256(restored).hexdigest() == expected:
                    temporary_path.write_bytes(restored)
                    actual = expected

            if actual != expected:
                raise ValueError(
                    f"Checksum mismatch for {filename}"
                )

            temporary_path.replace(file_path)

            print(f"Downloaded and verified: {filename}")

        finally:
            if temporary_path.exists():
                temporary_path.unlink()

    print("All raw datasets are available.")


if __name__ == "__main__":
    download_raw_data()

