"""Source loading and normalized column/date handling."""
import pandas as pd
from config import SOURCE_FILE

def load_sources(path=SOURCE_FILE):
    if not path.exists(): raise FileNotFoundError(f"Source workbook not found: {path}")
    sales = pd.read_excel(path, sheet_name="Sales_Transactions")
    reports = pd.read_excel(path, sheet_name="Daily_Report_Register")
    sales["Date"] = pd.to_datetime(sales["Date"], errors="coerce")
    reports["Report_Date"] = pd.to_datetime(reports["Report_Date"], errors="coerce")
    return sales, reports
