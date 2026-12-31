"""Shared deterministic cleaning decisions used by Tasks 03, 04 and 06."""
import pandas as pd
from common.validation import validate_row

def build_cleaning_decisions(sales):
    data=sales.copy().reset_index(drop=True)
    data["Source_Row_Number"] = data.index + 2
    by_id={}
    for i,row in data.iterrows():
        tid=row.get("Transaction_ID")
        if pd.notna(tid): by_id.setdefault(tid,[]).append(i)
    exact_copy_indices=set(); conflict_indices=set()
    compare_cols=[c for c in sales.columns]
    for tid,idxs in by_id.items():
        if len(idxs)>1:
            first=data.loc[idxs[0],compare_cols]
            if all(data.loc[j,compare_cols].equals(first) for j in idxs[1:]): exact_copy_indices.update(idxs[1:])
            else: conflict_indices.update(idxs)
    records=[]; issue_rows=[]
    for i,row in data.iterrows():
        issues=validate_row(row)
        if i in exact_copy_indices: decision="EXCLUDE_EXACT_DUPLICATE_COPY"; reason="Full source row exactly repeats an earlier row; retain the first copy."
        elif i in conflict_indices: decision="QUARANTINE_CONFLICTING_ID"; reason="Transaction_ID is reused by non-identical rows; quarantine every row in the conflicting ID group."
        elif issues: decision="QUARANTINE_FOR_REVIEW"; reason="; ".join(x[1] for x in issues)
        else: decision="KEEP_AS_VALID_RECORDED"; reason="All documented required-field, store, product, arithmetic and status checks passed."
        row_issues=list(issues)
        if i in conflict_indices:
            row_issues.append(("CONFLICTING_TRANSACTION_ID", "Transaction_ID is reused by non-identical source rows; every row in the ID group is quarantined.", "High"))
        issue_codes="; ".join(x[0] for x in row_issues)
        records.append({"Source_Row_Number":int(row.Source_Row_Number),"Source_Record_ID":f"SALES_ROW_{int(row.Source_Row_Number):04d}","Transaction_ID":row.get("Transaction_ID"),"Decision":decision,"Reason":reason,"Issue_Flags":"; ".join([x[0] for x in row_issues]),"Original_Record_Status":row.get("Record_Status"),"Original_Record_JSON":row[compare_cols].to_json(date_format="iso"),"Cleaned_Record_JSON":row[compare_cols].to_json(date_format="iso") if decision=="KEEP_AS_VALID_RECORDED" else "", "Source_Reference":"datasets/original/Retail_Brain_Datasets.xlsx | Sales_Transactions"})
        for code,desc,severity in row_issues:
            issue_rows.append({"Issue_ID":f"ISSUE_{len(issue_rows)+1:04d}","Source_Row_Number":int(row.Source_Row_Number),"Source_Record_ID":f"SALES_ROW_{int(row.Source_Row_Number):04d}","Transaction_ID":row.get("Transaction_ID"),"Issue_Type":code,"Issue_Description":desc,"Issue_Severity":severity,"Business_Impact":"May distort transaction counts, quantity, gross/net sales or store/product/channel reporting.","Evidence_Required":"Original receipt/order record, POS export, store register and manager confirmation as applicable.","Investigation_Status":"Open - evidence required","Resolution":"Quarantined pending review" if decision.startswith("QUARANTINE") else "Issue flag retained for review","Decision_Reason":reason})
    audit=pd.DataFrame(records); issues=pd.DataFrame(issue_rows)
    kept=data[audit.Decision.eq("KEEP_AS_VALID_RECORDED")].copy()
    quarantine=data[audit.Decision.str.startswith("QUARANTINE")].copy()
    duplicates=data[audit.Decision.eq("EXCLUDE_EXACT_DUPLICATE_COPY")].copy()
    return audit,issues,kept,quarantine,duplicates
