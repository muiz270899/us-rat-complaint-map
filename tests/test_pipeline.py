import importlib.util
from pathlib import Path
spec = importlib.util.spec_from_file_location("fetch", Path(__file__).parents[1] / "pipeline/fetch.py")
fetch = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fetch)

def test_norm_date_rejects_invalid_dates():
    assert fetch.norm_date("2026-02-30") == ""
    assert fetch.norm_date("not-a-date") == ""
    assert fetch.norm_date("2026-11-26T00:00:00") == "2026-11-26"
