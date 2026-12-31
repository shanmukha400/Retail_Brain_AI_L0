"""Run unittest suite and save genuine test outcomes as CSV."""
import csv, sys, unittest
from pathlib import Path

class RecordingResult(unittest.TextTestResult):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs); self.rows=[]
    def addSuccess(self,test):
        super().addSuccess(test); self.rows.append({"Test":test.id(),"Expected":"Assertions pass","Actual":"All assertions passed","Result":"PASS","Failure_Message":""})
    def addFailure(self,test,err):
        super().addFailure(test,err); self.rows.append({"Test":test.id(),"Expected":"Assertions pass","Actual":"Assertion failed","Result":"FAIL","Failure_Message":self._exc_info_to_string(err,test)})
    def addError(self,test,err):
        super().addError(test,err); self.rows.append({"Test":test.id(),"Expected":"Assertions pass","Actual":"Execution error","Result":"ERROR","Failure_Message":self._exc_info_to_string(err,test)})

class RecordingRunner(unittest.TextTestRunner):
    resultclass=RecordingResult

def main():
    root=Path(__file__).resolve().parents[1]
    sys.path.insert(0,str(root))
    suite=unittest.defaultTestLoader.discover(str(root/"tests"),pattern="test_*.py")
    result=RecordingRunner(verbosity=2).run(suite)
    out=root/"outputs"/"task_07"/"automated_test_results.csv"; out.parent.mkdir(parents=True,exist_ok=True)
    with out.open("w",newline="",encoding="utf-8") as f:
        writer=csv.DictWriter(f,fieldnames=["Test","Expected","Actual","Result","Failure_Message"]); writer.writeheader(); writer.writerows(result.rows)
    print(f"Saved actual test outcomes to {out}")
    return 0 if result.wasSuccessful() else 1
if __name__=="__main__": sys.exit(main())
