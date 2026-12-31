"""Task 02: Initial Unverified Summary."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.pipeline import task02
if __name__ == "__main__":
    task02()
