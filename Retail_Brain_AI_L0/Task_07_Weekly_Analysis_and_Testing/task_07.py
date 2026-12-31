"""Task 07: analysis and reproducibility tests."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.pipeline import task07
from pathlib import Path
import pandas as pd
from config import OUTPUT_DIR

def main():
    task07()
    questions=[
      ("What are store-wise weekly net sales?","Answerable within valid recorded ledger rows","weekly_store_sales.csv"),
      ("How did CB01 change across the selected two weeks?","Answerable within selected scope","week1_week2_comparison.csv"),
      ("Which product/channel contributed sales?","Answerable within valid recorded ledger rows","product_weekly_sales.csv; channel_sales.csv"),
      ("Was a missing report a zero-sales day?","Not answerable from missing status","Obtain a signed report or manager confirmation."),
      ("Why does a report differ from ledger?","Requires investigation","Check POS, online orders, cutoff, voids/refunds and report evidence."),
      ("Is this a long-term demand trend?","Not answerable","Synthetic educational dataset; limited evidence."),
      ("Was a same-looking distinct-ID purchase a duplicate?","Requires evidence","Inspect receipt/order references; do not infer duplicate from similarity."),
    ]
    pd.DataFrame(questions,columns=["Business_Question","Answerability","Evidence_or_Limitation"]).to_csv(OUTPUT_DIR/"task_07"/"business_question_register.csv",index=False)
if __name__ == "__main__": main()
