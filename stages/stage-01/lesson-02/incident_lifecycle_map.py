#!/usr/bin/env python3
"""Lesson 2 Lab: Map Northstar Meridian Logistics SOC tasks to NIST CSF 2.0,
NIST SP 800-61 Rev. 3 (April 2025), and SOC-CMM domains."""
import json
from collections import Counter
from pathlib import Path

CSF_ORDER = ["Govern", "Identify", "Protect", "Detect", "Respond", "Recover"]
PREPARE_FUNCTIONS = {"Govern", "Identify", "Protect"}
RESPONSE_FUNCTIONS = {"Detect", "Respond", "Recover"}

def load_tasks(path: Path | None = None) -> list[dict]:
    p = path or Path(__file__).with_name("csf_soc_tasks.json")
    return json.loads(p.read_text(encoding="utf-8"))

def audit_lifecycle_coverage(tasks: list[dict]) -> dict:
    by_func = Counter(t["csf_function"] for t in tasks)
    missing = [f for f in CSF_ORDER if by_func[f] == 0]
    prepare_count = sum(by_func[f] for f in PREPARE_FUNCTIONS)
    response_count = sum(by_func[f] for f in RESPONSE_FUNCTIONS)
    return {
        "total_tasks": len(tasks),
        "by_csf_function": {f: by_func[f] for f in CSF_ORDER},
        "prepare_pillar_tasks": prepare_count,
        "response_pillar_tasks": response_count,
        "missing_functions": missing,
        "csf2_complete": len(missing) == 0,
    }

if __name__ == "__main__":
    tasks = load_tasks()
    report = audit_lifecycle_coverage(tasks)
    print("=== Northstar Meridian Logistics — NIST CSF 2.0 & SP 800-61 Rev. 3 Map ===")
    for t in tasks:
        print(f"  [{t['task_id']}] {t['csf_function']:<8} | {t['sp800_61r3_phase']:<28} | {t['task']}")
    print(f"\nPrepare (Govern/Identify/Protect): {report['prepare_pillar_tasks']} tasks")
    print(f"Respond (Detect/Respond/Recover):  {report['response_pillar_tasks']} tasks")
    print(f"CSF 2.0 Full Coverage:             {report['csf2_complete']} (missing={report['missing_functions']})")
