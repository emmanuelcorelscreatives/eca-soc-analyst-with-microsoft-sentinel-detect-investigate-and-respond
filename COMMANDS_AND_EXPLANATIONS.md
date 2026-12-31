# Commands, KQL & Line-by-Line Explanation Guide — SOC Analyst with Microsoft Sentinel (2027)

**Course:** SOC Analyst with Microsoft Sentinel 2027: Detect, Investigate and Respond  
**Instructor:** Emmanuel Corels (Emmanuel Corels Academy)  
**Lab Data Policy:** 100% synthetic identities, hostnames (`northstarmeridian.example`), and RFC 5737 test IP addresses.

---

## Stage 1 — Lesson 1: What a SOC Analyst Does — Tiers, Playbooks & Response Loop (2027)

### Copy-Pasteable Commands (Run in VS Code Integrated Terminal)

```bash
# 1. Clone the course repository and open it in VS Code
git clone https://github.com/emmanuelcorelscreatives/eca-soc-analyst-with-microsoft-sentinel-detect-investigate-and-respond.git
cd eca-soc-analyst-with-microsoft-sentinel-detect-investigate-and-respond
code .

# 2. Navigate to the Lesson 1 lab folder
cd stages/stage-01/lesson-01

# 3. Run the failure-first naive triage baseline
python3 naive_triage.py

# 4. Run the entity-correlated Detect-Investigate-Respond loop
python3 soc_triage_loop.py

# 5. Verify both behaviors with pytest
pytest -v
```

### Line-by-Line Explanation: Why Naive Triage Fails vs. How Entity Correlation Works

#### 1. Naive Baseline (`naive_triage.py`)
- **Lines 17–23 (`if "PowerShell" in ev["title"]: decision = "CLOSE_AS_NOISE_UNVERIFIED"`):**  
  Because nightly backup scripts (`ALT-1001`, `ALT-1003`) trigger noisy PowerShell alerts, a tired analyst writes a blanket keyword filter. That filter silently closes `ALT-1005` (an encoded PowerShell payload launched from Outlook on `NSM-WKS-042`) as noise — a **missed true positive**.
- **Line 15 (`correlated_incidents = 0`):**  
  Alerts are processed strictly one row at a time. The analyst never sees that `ALT-1002` (impossible-travel Entra sign-in), `ALT-1004` (hidden inbox forwarding rule), and `ALT-1005` (encoded PowerShell) all belong to the exact same user (`tunde.okonkwo@northstarmeridian.example`), device (`NSM-WKS-042`), and attacker IP (`198.51.100.74`) within 8 minutes.

#### 2. Production Entity-Correlated Loop (`soc_triage_loop.py`)
- **Lines 27–38 (Documented Benign Filtering + Tuning Recommendation):**  
  Instead of discarding alerts by tool name, Tier 1 closes only verified benign patterns (`known_benign_pattern == True`) and immediately attaches a tuning recommendation (signed-script exclusion or travel watchlist entry) so Tier 3 removes the noise at the source.
- **Lines 42–44 (`grouped[(ev["account_upn"], ev["device_name"])].append(ev)`):**  
  Mirrors how Microsoft Sentinel correlates alerts into a single **Incident** (`INC-2027-0104`) by shared entities across `SigninLogs`, `OfficeActivity`, and `DeviceProcessEvents`.
- **Lines 48–52 (Timeline Reconstruction & Tier Escalation):**  
  Sorts linked alerts chronologically (`key=lambda x: x["time_utc"]`), extracts the MITRE ATT&CK progression (`Initial Access -> Collection -> Execution`), and automatically escalates the multi-stage incident to **Tier 2** with concrete containment and Tier 3 hunting handoff steps.
