# Starter KQL Queries (Microsoft Sentinel & Defender XDR)

These starter Kusto Query Language (KQL) queries are ready to copy into **Microsoft Defender portal → Hunting → Advanced hunting** or **Log Analytics → Logs** once you onboard your lab workspace in Stage 1–2.

| File | Purpose | Primary Table |
|---|---|---|
| `01_triage_high_severity_incidents.kql` | Tier 1 shift-start queue: open High & Medium incidents ordered by creation time | `SecurityIncident` |
| `02_failed_signin_spike.kql` | Detect brute-force / password-spray bursts per user and source IP | `SigninLogs` |
| `03_suspicious_powershell_encoded.kql` | Surface encoded or hidden-window PowerShell executions on endpoints | `DeviceProcessEvents` |
| `04_alert_to_closure_summary.kql` | Summarize closed incidents by classification (TruePositive vs. FalsePositive) for SOC metrics | `SecurityIncident` |
