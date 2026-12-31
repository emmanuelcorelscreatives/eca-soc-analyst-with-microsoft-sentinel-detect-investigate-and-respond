# Stage 1, Lesson 1: What a SOC Analyst Does — Tiers, Playbooks & Response Loop (2027)

## Learning Objectives
1. Distinguish **Tier 1 (Triage)**, **Tier 2 (Investigation & Containment)**, and **Tier 3 (Threat Hunting & Detection Engineering)** roles inside a 2027 SOC.
2. Trace a multi-stage security incident from raw log ingestion to documented closure using **Microsoft Sentinel in the Microsoft Defender portal**.
3. See why naive, uncorrelated FIFO alert triage misses live intrusions — and how entity correlation links `SigninLogs`, `OfficeActivity`, and `DeviceProcessEvents` into one actionable incident.

## Files in This Lab
- `sample_alert_events.json` — 6 synthetic Northstar Meridian Logistics alerts (RFC 5737 test IPs only)
- `naive_triage.py` — failure-first baseline demonstrating why crude keyword filters bury a real compromise
- `soc_triage_loop.py` — entity-correlated Detect → Triage → Investigate → Respond → Hunt walkthrough
- `test_soc_triage_loop.py` — offline `pytest` verification checks
- `tier1_job_description_map.md` — real Tier 1 job responsibilities mapped to Stages 1–10
- `Lesson_01_Cheat_Sheet.pdf` — printable 1-page quick reference

## Run Locally (Zero Cost, Offline)
```bash
cd stages/stage-01/lesson-01
python3 naive_triage.py
python3 soc_triage_loop.py
pytest -v
```
