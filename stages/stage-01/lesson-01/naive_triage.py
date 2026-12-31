#!/usr/bin/env python3
"""Lesson 1 Failure-First Demo: Naive alert triage that treats every alert in isolation.

Why this fails in a real SOC:
1. It processes alerts strictly in arrival order (FIFO) instead of correlating shared entities.
2. It uses a crude keyword filter ("PowerShell") that lumps a real intrusion in with noisy backups.
3. It never links SigninLogs + OfficeActivity + DeviceProcessEvents into a single incident,
   so Tier 1 wastes shift time on false positives while a live compromise escalates.
"""
import json
from pathlib import Path

EVENTS_PATH = Path(__file__).parent / "sample_alert_events.json"


def run_naive_triage(events: list[dict]) -> dict:
    actions = []
    correlated_incidents = 0  # Naive triage never correlates across tables!
    for ev in events:
        if "PowerShell" in ev["title"]:
            # Crude rule: assumes PowerShell alerts are routine admin noise
            decision = "CLOSE_AS_NOISE_UNVERIFIED"
        elif ev["severity"] == "High":
            decision = "SINGLE_ALERT_TICKET"
        else:
            decision = "IGNORE_LOW_SEVERITY"
        actions.append({
            "alert_id": ev["alert_id"],
            "severity": ev["severity"],
            "account": ev["account_upn"],
            "decision": decision,
        })

    missed_true_positives = [
        a["alert_id"]
        for a, ev in zip(actions, events)
        if not ev["known_benign_pattern"] and a["decision"] == "CLOSE_AS_NOISE_UNVERIFIED"
    ]
    return {
        "mode": "naive_fifo_uncorrelated",
        "total_alerts": len(events),
        "correlated_incidents": correlated_incidents,
        "missed_true_positives": missed_true_positives,
        "actions": actions,
    }


if __name__ == "__main__":
    data = json.loads(EVENTS_PATH.read_text(encoding="utf-8"))
    result = run_naive_triage(data)
    print("=== NAIVE TRIAGE OUTPUT (FAILURE-FIRST BASELINE) ===")
    print(f"Total alerts processed : {result['total_alerts']}")
    print(f"Correlated incidents   : {result['correlated_incidents']}")
    print(f"MISSED TRUE POSITIVES  : {result['missed_true_positives']}")
    for row in result["actions"]:
        print(f"  {row['alert_id']} [{row['severity']:<6}] {row['account']:<42} -> {row['decision']}")
