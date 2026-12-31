# Retail Brain AI – L0 Dataset Preparation

> **Synthetic educational case study.** The workbook contains invented records and does not represent actual business transactions.

## Overview
A beginner-friendly data preparation workflow for a fictional two-store bakery: CB01 – Campus Bakery and FB02 – Family Bakery. Products are White Bread (₹40) and Whole Wheat Bread (₹50), sold through Counter Sales and Online Orders. Daily reporting cutoff is 18:00.

## Verified source profile
The supplied workbook contains **650 sales transaction rows** and **520 daily report rows**. Transaction dates span **2026-01-05 to 2026-06-13** (160 distinct dates). Daily report dates span **2026-01-05 to 2026-09-21** (260 dates, one row per store/date). It has 648 distinct nonblank transaction IDs; TX008 is an exact repeated row and TX065 is a conflicting reused ID. Report statuses: 514 Received, 2 Needs Reconciliation, 2 Missing and 2 Confirmed Zero Sales.

## Business rules
- Gross Sales = Quantity × Unit Price; Net Sales = Gross Sales − Discount.
- Product prices are fixed by product: White Bread ₹40; Whole Wheat Bread ₹50.
- Quantity must be a positive whole number; discount must be between zero and gross inclusive.
- Missing daily report is **UNKNOWN**, never zero. Confirmed Zero Sales is an explicit reported ₹0.
- Exact full-row duplicate copies are excluded after retaining one. If an ID is reused by non-identical rows, **all rows in that ID group are quarantined**. Similar purchases with distinct IDs are not automatically deleted.
- Original workbook is read-only; all outputs are derived.

## Seven official tasks
1. Business and Source Records
2. Initial Unverified Summary
3. Data Quality Investigation
4. Cleaning Decisions and Duplicate Investigation
5. Report Reconciliation and Verification
6. Cleaned Working Dataset and Traceability
7. Weekly Sales Analysis, Business Questions, Change Tests and Reproducibility

Each task has its own Python entry point and README. There is no official Task 08. Supplementary automated tests are in `tests/`.

## Setup (Windows / VS Code)
```powershell
py -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python main.py
python tests/run_tests.py
```
Run an individual task from project root, e.g. `python Task_03_Data_Quality_Investigation/task_03.py`.

## Outputs
Generated task-specific CSV/JSON files are in `outputs/task_01` through `outputs/task_07`; narrative summaries are in `reports/`. Task 03 includes an issue investigation register; Task 06 contains cleaned rows, quarantined rows, one decision per source row and row accounting. Task 07 includes store/product/channel weekly analysis, two-week comparison, preliminary-vs-cleaned comparison, business question register and same-rule source recalculation.

## Testing and reproducibility
Tests use real assertions against loaded source data and temporary working copies; they do not edit the original workbook. `python tests/run_tests.py` records genuine per-test outcomes in `outputs/task_07/automated_test_results.csv`. Run the full project twice to reproduce outputs. The verification is an independent recalculation under the same documented rules, not an external audit.

## Limitations
Daily report coverage extends beyond the transaction date range. A zero transaction-derived subtotal means no valid recorded rows were found for that store/date, not proof of zero actual sales. Report differences require source evidence and owner review. This synthetic dataset cannot establish real demand or long-term trends.

## Folder structure
```text
Retail_Brain_AI_L0/
  datasets/original/  datasets/working/
  common/  documentation/  tests/
  Task_01_.../ through Task_07_.../
  outputs/task_01/ through outputs/task_07/
  reports/  config.py  main.py  requirements.txt
```

Educational purpose: demonstrate source profiling, validation, duplicate investigation, reconciliation, traceability, analysis and reproducibility.
