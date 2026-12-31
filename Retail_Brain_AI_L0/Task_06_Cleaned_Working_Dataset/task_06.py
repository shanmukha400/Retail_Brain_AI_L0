"""Task 06: Cleaned Working Dataset and Traceability."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.pipeline import task06
if __name__ == "__main__":
    task06()
