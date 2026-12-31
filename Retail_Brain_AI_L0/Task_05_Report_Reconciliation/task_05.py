"""Task 05: Report Reconciliation and Verification."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.pipeline import task05
if __name__ == "__main__":
    task05()
