"""Run every stage in order. If one stage stops, the next one does not start."""
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).parent
STAGES = ["1_bronze.py", "2_silver.py", "3_gold.py", "4_dashboard.py"]

if __name__ == "__main__":
    for stage in STAGES:
        print("\n---", stage)
        result = subprocess.run([sys.executable, str(HERE / stage), *sys.argv[1:]])
        if result.returncode != 0:
            sys.exit(f"Stopped at {stage}. Fix it, then run the pipeline again.")
    print("\nPipeline finished.")
