import json
from pathlib import Path

HERE = Path(__file__).parent

def test_all_roe_rules_are_required():
    data = json.loads((HERE / "roe_checklist.json").read_text(encoding="utf-8"))
    assert len(data["rules"]) == 7
    assert all(rule["required"] for rule in data["rules"])

def test_restricted_samples_are_real_person_data():
    data = json.loads((HERE / "sample_data.json").read_text(encoding="utf-8"))
    restricted = [s for s in data["samples"] if s["classification"] == "restricted"]
    assert len(restricted) == 2
    assert all(s["contains_real_person"] for s in restricted)
    allowed = [s for s in data["samples"] if s["classification"] in {"synthetic", "public"}]
    assert len(allowed) == 3
