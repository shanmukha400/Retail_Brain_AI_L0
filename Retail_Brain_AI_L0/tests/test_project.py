import unittest, tempfile, shutil, hashlib, subprocess, sys
from pathlib import Path
import pandas as pd
from common.cleaning import build_cleaning_decisions
from common.data import load_sources
from common.validation import validate_row
from config import SOURCE_FILE

class ProjectTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.sales, cls.reports = load_sources()
    def test_exact_duplicate_copy_excluded_once(self):
        a,_,kept,_,dups=build_cleaning_decisions(self.sales); self.assertEqual(len(dups),1); self.assertEqual((a[a.Transaction_ID.eq("TX008")].Decision=="KEEP_AS_VALID_RECORDED").sum(),1); self.assertEqual((a[a.Transaction_ID.eq("TX008")].Decision=="EXCLUDE_EXACT_DUPLICATE_COPY").sum(),1)
    def test_conflicting_transaction_id_all_quarantined(self):
        a,_,_,q,_=build_cleaning_decisions(self.sales); rows=a[a.Transaction_ID.eq("TX065")]; self.assertEqual(len(rows),2); self.assertTrue(rows.Decision.eq("QUARANTINE_CONFLICTING_ID").all()); self.assertEqual((q.Transaction_ID=="TX065").sum(),2)
    def test_similar_distinct_ids_not_auto_deleted(self):
        a,_,_,_,_=build_cleaning_decisions(self.sales); self.assertTrue((a[a.Transaction_ID.isin(["TX010"])].Decision=="KEEP_AS_VALID_RECORDED").all())
    def test_invalid_discount_flagged(self):
        row=self.sales[self.sales.Transaction_ID.eq("TX041")].iloc[0]; self.assertIn("INVALID_DISCOUNT",[x[0] for x in validate_row(row)])
    def test_missing_report_remains_unknown(self):
        row=self.reports[self.reports.Report_Status.eq("Missing")].iloc[0]; self.assertTrue(pd.isna(row.Reported_Sales_INR)); self.assertEqual(int((self.reports.Report_Status=="Missing").sum()),2)
    def test_confirmed_zero_is_explicit_zero(self):
        rows=self.reports[self.reports.Report_Status.eq("Confirmed Zero Sales")]; self.assertEqual(len(rows),2); self.assertTrue(rows.Reported_Sales_INR.eq(0).all())
    def test_missing_ids_are_detected(self):
        row=self.sales.iloc[0].copy(); row["Transaction_ID"]=None; self.assertIn("MISSING_REQUIRED_VALUE",[x[0] for x in validate_row(row)])
    def test_source_file_unchanged_by_loading(self):
        before=hashlib.sha256(SOURCE_FILE.read_bytes()).hexdigest(); load_sources(); after=hashlib.sha256(SOURCE_FILE.read_bytes()).hexdigest(); self.assertEqual(before,after)
    def test_all_source_rows_accounted_for(self):
        a,_,k,q,d=build_cleaning_decisions(self.sales); self.assertEqual(len(a),len(self.sales)); self.assertEqual(len(k)+len(q)+len(d),len(self.sales))
    def test_business_rule_wording_is_explicit(self):
        from common.business_rules import gross_sales,net_sales,valid_discount
        self.assertEqual(gross_sales(2,40),80); self.assertEqual(net_sales(80,10),70); self.assertTrue(valid_discount(80,80)); self.assertFalse(valid_discount(80,81))

    def test_changed_input_copy_changes_validation_not_original(self):
        with tempfile.TemporaryDirectory() as td:
            copy=Path(td)/"working_copy.xlsx"; shutil.copy2(SOURCE_FILE,copy)
            original_hash=hashlib.sha256(SOURCE_FILE.read_bytes()).hexdigest()
            changed=self.sales.copy(); changed.loc[0,"Quantity"]=changed.loc[0,"Quantity"]+1
            reports=self.reports.copy()
            with pd.ExcelWriter(copy,engine="openpyxl") as writer:
                changed.to_excel(writer,sheet_name="Sales_Transactions",index=False)
                reports.to_excel(writer,sheet_name="Daily_Report_Register",index=False)
            from common.data import load_sources
            modified,_=load_sources(copy)
            self.assertIn("GROSS_ARITHMETIC_MISMATCH",[x[0] for x in validate_row(modified.iloc[0])])
            self.assertEqual(original_hash,hashlib.sha256(SOURCE_FILE.read_bytes()).hexdigest())
    def test_business_rule_change_is_applied(self):
        from common.business_rules import PRODUCT_PRICES
        old=PRODUCT_PRICES["White Bread"]
        try:
            PRODUCT_PRICES["White Bread"]=45
            row=self.sales[self.sales.Product.eq("White Bread")].iloc[0]
            self.assertIn("PRICE_MISMATCH",[x[0] for x in validate_row(row)])
        finally: PRODUCT_PRICES["White Bread"]=old
    def test_repeated_pipeline_run_reproduces_weekly_output(self):
        import subprocess, sys
        path=Path(__file__).resolve().parents[1]/"outputs"/"task_07"/"week1_week2_comparison.csv"
        before=hashlib.sha256(path.read_bytes()).hexdigest()
        subprocess.run([sys.executable,"main.py"],cwd=path.parents[2],check=True,capture_output=True,text=True)
        after=hashlib.sha256(path.read_bytes()).hexdigest()
        self.assertEqual(before,after)

if __name__ == "__main__": unittest.main(verbosity=2)
