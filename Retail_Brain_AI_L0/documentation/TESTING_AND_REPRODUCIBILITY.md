# Testing and Reproducibility

Run `python tests/run_tests.py`; actual PASS/FAIL/ERROR outcomes are recorded in `outputs/task_07/automated_test_results.csv`. Tests assert duplicate handling, conflicting IDs, similar purchase retention, invalid discounts, missing vs confirmed-zero reports, missing IDs, source immutability, row accounting and business-rule calculations. Run `python main.py` to regenerate outputs. The source workbook is only read. Tests are genuine automated assertions, not hardcoded PASS rows.
