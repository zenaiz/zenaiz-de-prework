"""Bronze: keep a copy of every raw file, exactly as it arrived."""
from pathlib import Path
import shutil

HERE = Path(__file__).parent
RAW = HERE / "supplied" / "raw"
BRONZE = HERE / "output" / "bronze"

if __name__ == "__main__":
    BRONZE.mkdir(parents=True, exist_ok=True)
    for file in sorted(RAW.iterdir()):
        shutil.copy(file, BRONZE / file.name)
        print("Copied", file.name)
