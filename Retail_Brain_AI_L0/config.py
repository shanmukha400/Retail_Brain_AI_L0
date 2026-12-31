from pathlib import Path
ROOT = Path(__file__).resolve().parent
SOURCE_FILE = ROOT / "datasets" / "original" / "Retail_Brain_Datasets.xlsx"
OUTPUT_DIR = ROOT / "outputs"
REPORT_DIR = ROOT / "reports"
STORE_NAMES = {"CB01": "Campus Bakery", "FB02": "Family Bakery"}
PRODUCT_PRICES = {"White Bread": 40, "Whole Wheat Bread": 50}
SALES_CHANNELS = {"Counter Sales", "Online Orders"}
REPORTING_CUTOFF = "18:00"
