from incident_lifecycle_map import load_tasks, audit_lifecycle_coverage

def test_full_csf2_coverage():
    report = audit_lifecycle_coverage(load_tasks())
    assert report["total_tasks"] == 6
    assert report["csf2_complete"] is True
    assert report["missing_functions"] == []
    assert report["prepare_pillar_tasks"] == 3
    assert report["response_pillar_tasks"] == 3

def test_detects_missing_govern_gap():
    tasks = [t for t in load_tasks() if t["csf_function"] != "Govern"]
    report = audit_lifecycle_coverage(tasks)
    assert report["csf2_complete"] is False
    assert report["missing_functions"] == ["Govern"]
