"""Run the seven official tasks in order and return a meaningful exit code."""
import sys
from common.pipeline import task01,task02,task03,task04,task05,task06
from Task_07_Weekly_Analysis_and_Testing.task_07 import main as task07
TASKS=[task01,task02,task03,task04,task05,task06,task07]
def main():
    failures=[]
    for number,fn in enumerate(TASKS,1):
        print(f"\n{'='*72}\nRUNNING OFFICIAL TASK {number:02d}\n{'='*72}")
        try: fn()
        except Exception as exc:
            failures.append((number,exc)); print(f"FAILED Task {number:02d}: {exc}")
            break
    if failures: return 1
    print("\nAll seven official tasks completed successfully.")
    return 0
if __name__ == "__main__": sys.exit(main())
