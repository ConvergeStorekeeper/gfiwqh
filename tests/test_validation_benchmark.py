# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
import importlib.util
from pathlib import Path

def test_validation_benchmark():
    path = Path(__file__).resolve().parents[1] / "benchmarks" / "evaluate_validation.py"
    spec = importlib.util.spec_from_file_location("evaluate_validation",path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    cases = module.evaluate()
    assert len(cases)==12
    assert all(c["passed"] for c in cases), cases
