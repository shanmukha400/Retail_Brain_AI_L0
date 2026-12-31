# Project Execution Guide

1. Extract the ZIP and open `Retail_Brain_AI_L0` in VS Code.
2. Create a virtual environment: `py -m venv .venv`; activate with `.venv\Scripts\activate` on Windows.
3. Install dependencies: `python -m pip install -r requirements.txt`.
4. Run all seven official tasks: `python main.py`. A non-zero exit code indicates a task failure.
5. Run individual task scripts from the project root; each script also resolves the project root when invoked by path.
6. Run automated assertions and record actual outcomes: `python tests/run_tests.py`.
7. Inspect `outputs/task_01` through `outputs/task_07` and `reports/`.

The workbook in `datasets/original/` is read-only. Tests that change data operate on temporary copies. To restore a working copy, discard the temporary file; rerun `python main.py` against the unchanged original source.
