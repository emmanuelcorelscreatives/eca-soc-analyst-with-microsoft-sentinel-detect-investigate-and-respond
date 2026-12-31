#!/usr/bin/env python3
"""Lesson 1 Production Walkthrough: Entity-Correlated Detect-Investigate-Respond Loop.

Maps synthetic Microsoft Sentinel / Defender XDR alerts across the full SOC workflow:
  1. Detect      -> Ingest from SigninLogs, OfficeActivity, DeviceProcessEvents
  2. Triage (T1) -> Separate verified benign patterns from true-positive candidates
  3. Correlate   -> Group linked alerts by (account_upn, device_name) into one incident
  4. Investigate (T2) -> Reconstruct the multi-stage MITRE ATT&CK timeline & blast radius
  5. Respond & Hunt (T2/T3) -> Contain identity/device, tune noisy rules, close with evidence
"""
from collections import defaultdict
import json
from pathlib import Path

EVENTS_PATH = Path(__file__).parent / "sample_alert_events.json"

SENTINEL_BLADE_MAP = {
    "Detect": "Defender portal -> System -> Data connectors & Analytics rules",
    "Triage (Tier 1)": "Defender portal -> Investigation & response -> Incidents & alerts",
    "Investigate (Tier 2)": "Defender portal -> Hunting -> Advanced hunting (KQL) & Entity graph",
    "Respond (Tier 2 / SOAR)": "Defender portal -> Automation -> Playbooks & Containment actions",
    "Hunt & Tune (Tier 3)": "Defender portal -> Hunting -> Custom detections & Rule tuning",
}


def run_soc_loop(events: list[dict]) -> dict:
    benign_closed = []
    suspicious = []

    # Step 1 (Tier 1 Triage): Filter verified benign patterns with explicit documentation,
    # never by blindly matching a tool name like "PowerShell".
    for ev in events:
        if ev.get("known_benign_pattern"):
            benign_closed.append({
                "alert_id": ev["alert_id"],
                "classification": "BenignPositive_ExpectedActivity",
                "tuning_recommendation": (
                    f"Add signed-script exclusion for {ev['account_upn']} on {ev['device_name']}"
                    if ev["table"] == "DeviceProcessEvents"
                    else f"Document approved travel IP {ev['source_ip']} in watchlist"
                ),
            })
        else:
            suspicious.append(ev)

    # Step 2 (Sentinel Incident Correlation): Group related alerts by entity pair
    # (account_upn, device_name) so analysts investigate one attack story, not isolated rows.
    grouped: dict[tuple[str, str], list[dict]] = defaultdict(list)
    for ev in suspicious:
        grouped[(ev["account_upn"], ev["device_name"])].append(ev)

    incidents = []
    for idx, ((account, device), group) in enumerate(sorted(grouped.items()), start=1):
        ordered = sorted(group, key=lambda x: x["time_utc"])
        tactics = list(dict.fromkeys(e["mitre_tactic"] for e in ordered))
        techniques = list(dict.fromkeys(e["mitre_technique"] for e in ordered))
        is_multistage = len(ordered) >= 2
        assigned_tier = "Tier 2 (Escalated Incident Investigation)" if is_multistage else "Tier 1 (Initial Triage)"
        incidents.append({
            "incident_id": f"INC-2027-010{idx + 3}",
            "account_upn": account,
            "device_name": device,
            "source_ips": sorted({e["source_ip"] for e in ordered}),
            "alert_ids": [e["alert_id"] for e in ordered],
            "alert_count": len(ordered),
            "tables_involved": sorted({e["table"] for e in ordered}),
            "mitre_tactics": tactics,
            "mitre_techniques": techniques,
            "assigned_tier": assigned_tier,
            "recommended_actions": [
                "Revoke active Entra ID refresh tokens & require password/MFA reset",
                "Isolate endpoint NSM-WKS-042 in Defender for Endpoint",
                "Remove malicious inbox forwarding rule via Exchange / Graph playbook (with human approval)",
                "Hand off indicators (198.51.100.74, T1114.003) to Tier 3 for proactive hunting",
            ],
        })

    fp_rate = round((len(benign_closed) / len(events)) * 100.0, 1) if events else 0.0
    return {
        "mode": "entity_correlated_soc_loop",
        "total_alerts": len(events),
        "benign_closed_count": len(benign_closed),
        "true_positive_alert_count": len(suspicious),
        "false_positive_rate_pct": fp_rate,
        "incidents": incidents,
        "benign_closed": benign_closed,
        "sentinel_blade_map": SENTINEL_BLADE_MAP,
    }


if __name__ == "__main__":
    data = json.loads(EVENTS_PATH.read_text(encoding="utf-8"))
    report = run_soc_loop(data)
    print("=== ENTITY-CORRELATED SOC LOOP REPORT ===")
    print(f"Total alerts ingested      : {report['total_alerts']}")
    print(f"Benign / expected closed   : {report['benign_closed_count']} ({report['false_positive_rate_pct']}%)")
    print(f"True-positive alerts linked: {report['true_positive_alert_count']}")
    print(f"Correlated incidents       : {len(report['incidents'])}")
    for inc in report["incidents"]:
        print(f"\n  [{inc['incident_id']}] {inc['account_upn']} on {inc['device_name']}")
        print(f"    Assigned Tier : {inc['assigned_tier']}")
        print(f"    Linked Alerts : {', '.join(inc['alert_ids'])} across {', '.join(inc['tables_involved'])}")
        print(f"    MITRE Chain   : {' -> '.join(inc['mitre_tactics'])} ({', '.join(inc['mitre_techniques'])})")
        print(f"    Source IPs    : {', '.join(inc['source_ips'])}")
        for step_num, act in enumerate(inc["recommended_actions"], start=1):
            print(f"    Action {step_num}      : {act}")
    print("\n=== SENTINEL DEFENDER-PORTAL WORKFLOW MAP ===")
    for stage, blade in report["sentinel_blade_map"].items():
        print(f"  {stage:<24} -> {blade}")
