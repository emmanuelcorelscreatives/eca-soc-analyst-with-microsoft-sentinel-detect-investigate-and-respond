import json
from pathlib import Path
from naive_triage import run_naive_triage
from soc_triage_loop import run_soc_loop

EVENTS = json.loads((Path(__file__).parent / "sample_alert_events.json").read_text(encoding="utf-8"))


def test_naive_triage_misses_true_positive_and_never_correlates():
    res = run_naive_triage(EVENTS)
    assert res["correlated_incidents"] == 0
    assert "ALT-1005" in res["missed_true_positives"]


def test_soc_loop_correlates_multistage_incident():
    report = run_soc_loop(EVENTS)
    assert report["total_alerts"] == 6
    assert report["benign_closed_count"] == 3
    assert report["true_positive_alert_count"] == 3
    assert len(report["incidents"]) == 1
    inc = report["incidents"][0]
    assert inc["incident_id"] == "INC-2027-0104"
    assert inc["alert_ids"] == ["ALT-1002", "ALT-1004", "ALT-1005"]
    assert inc["mitre_tactics"] == ["Initial Access", "Collection", "Execution"]
    assert "Tier 2" in inc["assigned_tier"]
