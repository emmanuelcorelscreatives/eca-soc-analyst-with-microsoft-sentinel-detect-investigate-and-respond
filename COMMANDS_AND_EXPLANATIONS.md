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

---

## Stage 1 — Lesson 2: Security Operations Frameworks — NIST CSF 2.0, NIST SP 800-61 Rev. 3, SOC-CMM & Incident Lifecycle

This lesson runs completely offline. It needs no Azure trial and no internet connection.

### Copy-Pasteable Commands (Run in the VS Code Integrated Terminal)

```bash
# 1. Open the cloned course repository in VS Code, then enter the Lesson 2 lab
cd stages/stage-01/lesson-02

# 2. Print the incident lifecycle map and the CSF 2.0 coverage audit
python3 incident_lifecycle_map.py

# 3. Failure-first check: remove the Govern task and show the missing function
python3 show_govern_gap.py

# 4. Verify both behaviors
pytest -v
```

### What the Lab Data Contains (`csf_soc_tasks.json`)

Six synthetic SOC tasks for Northstar Meridian Logistics. Each task records a task ID, a plain description, a NIST CSF 2.0 function, an incident lifecycle phase label, a SOC-CMM domain, and the Microsoft Sentinel or Defender portal area where the work happens.

| Task | CSF 2.0 function | Lifecycle phase | What the task does |
|---|---|---|---|
| SOC-01 | Govern | Prepare | Define the escalation policy and RACI matrix |
| SOC-02 | Identify | Prepare | Maintain the crown-jewel asset inventory and Entra ID risk watchlists |
| SOC-03 | Protect | Prepare | Enforce Conditional Access, MFA, and least-privilege Sentinel roles |
| SOC-04 | Detect | Detect & Analyze | Correlate SigninLogs, OfficeActivity, and DeviceProcessEvents |
| SOC-05 | Respond | Contain, Eradicate & Recover | Isolate NSM-WKS-042 and revoke a stolen token through a human-approved playbook |
| SOC-06 | Recover | Post-Incident Activity | Validate a clean rebuild, restore service, and run lessons learned |

### Line-by-Line Explanation: `incident_lifecycle_map.py`

- **Line 8 (`CSF_ORDER`):** Lists the six CSF 2.0 functions in framework order, with Govern first. The audit walks this list, so a missing function is always reported by name and in a stable order.
- **Line 9 (`PREPARE_FUNCTIONS`):** Groups Govern, Identify, and Protect. These are the policies, inventories, and safeguards built before an incident.
- **Line 10 (`RESPONSE_FUNCTIONS`):** Groups Detect, Respond, and Recover. These are the functions used to find, contain, and restore after an incident.
- **Lines 12–14 (`load_tasks`):** Reads `csf_soc_tasks.json` from the same folder as the script, so the lab works no matter which directory you start from.
- **Line 17 (`Counter`):** Counts how many tasks are tagged with each CSF function. Counting by function is the point: six tasks do not prove six functions, because two tasks could share one function while another function is absent.
- **Line 18 (`missing`):** Builds the list of functions in `CSF_ORDER` whose count is zero. An empty list means every function has at least one task.
- **Lines 19–20:** Add the task counts for the preparation pillar and the response pillar.
- **Line 27 (`csf2_complete`):** True only when `missing` is empty. The check tests every function by name instead of trusting the number of rows.
- **Lines 34–35:** Print each task with its CSF function and lifecycle phase, so you can see how the classic phase labels line up with the CSF 2.0 functions.
- **Lines 36–38:** Print the two pillar totals and whether coverage is complete, including the missing-function list.

### Line-by-Line Explanation: `show_govern_gap.py`

- **Line 4:** Reuses the same loader and the same audit function, so the gap check cannot drift from the main report.
- **Line 7:** Drops SOC-01, the Govern task, which recreates the audit meeting where nobody owned preparation.
- **Line 8:** Audits the remaining five tasks.
- **Lines 12–13:** Print `csf2_complete: False` and `missing_functions: ['Govern']`.

### Verified Output

```text
Prepare (Govern/Identify/Protect): 3 tasks
Respond (Detect/Respond/Recover):  3 tasks
CSF 2.0 Full Coverage:             True (missing=[])

Tasks audited:      5 (of 6)
csf2_complete:      False
missing_functions:  ['Govern']

pytest -v: 2 passed
```

### Why the Naive Check Fails

Counting rows and assuming six tasks means six functions fails because two tasks could share one function while another function is missing. The audit counts tasks per function and then names every function whose count is zero.

## Stage 1 — Lesson 3: Attacker Models — Cyber Kill Chain, MITRE ATT&CK v20, Pyramid of Pain & MITRE D3FEND (2027)

This lesson runs completely offline. It needs no Azure trial and no internet connection. Open the cloned course repository in Visual Studio Code, then use the integrated terminal.

### Copy-Pasteable Commands (Run in the VS Code Integrated Terminal)

```bash
# 1. Confirm the cloned repository, then enter the Lesson 3 lab
git remote -v && git log -1 --oneline && ls
cd stages/stage-01/lesson-03 && pwd && ls -la

# 2. Map the phishing-to-ransomware story onto Kill Chain stages, ATT&CK techniques, and Pyramid levels
python3 map_attack_story.py

# 3. Failure-first check: block only the hash and show what is still possible
python3 show_hash_only_gap.py

# 4. Verify the mapping and the Pyramid ranking
pytest -v
```

### What the Lab Data Contains (`attack_story.json`)

Five synthetic events for Northstar Meridian Logistics, from a phishing email to ransomware.

| Step | Kill Chain stage | ATT&CK | Indicator | Pyramid level |
|---|---|---|---|---|
| 1 | Delivery | Initial Access T1566 | invoice-portal.example | 3 Domain names |
| 2 | Exploitation | Execution T1059.001 | powershell.exe -enc | 6 TTPs |
| 3 | Installation | Persistence T1547.001 | Run key | 4 Network/host artifacts |
| 4 | Command and Control | Command and Control T1071.001 | 203.0.113.44 | 2 IP addresses |
| 5 | Actions on Objectives | Impact T1486 | 9f2c1a7e4b8d0c55 | 1 Hash values |

### Line-by-Line Explanation: `map_attack_story.py`

- **`PYRAMID`:** Maps each indicator type to a Pyramid of Pain level and a label, from hash at level 1 to TTP at level 6. The key is the indicator type stored in the JSON.
- **`load_story`:** Reads `attack_story.json` beside the script, so the lab still finds the story if the terminal starts in another folder.
- **`rank_indicator`:** Looks up the type and raises an error if the type is unknown, so a misspelled indicator cannot silently receive the wrong rank.
- **The report loop:** Prints each step with its Kill Chain stage, ATT&CK tactic, technique ID, and Pyramid level.
- **`max(...)`:** Compares Pyramid levels and keeps the event with the highest level. That is why the hardest indicator is chosen by durability, not by the order of the story.

### Line-by-Line Explanation: `show_hash_only_gap.py`

- **`blocked`:** Keeps only events whose indicator type is hash.
- **`remaining`:** Keeps every event a hash-only block would miss.
- **The printed gap:** Reports `Hash-only blocks: 1 of 5 events` and lists the phishing domain, the PowerShell TTP, the Run key artifact, and the command-and-control IP.
- **`TTP path still open`:** True when any remaining event is a TTP.

### Verified Output

```text
Northstar Meridian Logistics: phishing-to-ransomware
1. Delivery | Initial Access T1566 | invoice-portal.example -> Pyramid 3: Domain names
2. Exploitation | Execution T1059.001 | powershell.exe -enc -> Pyramid 6: TTPs
3. Installation | Persistence T1547.001 | HKCU\Software\Microsoft\Windows\CurrentVersion\Run -> Pyramid 4: Network/host artifacts
4. Command and Control | Command and Control T1071.001 | 203.0.113.44 -> Pyramid 2: IP addresses
5. Actions on Objectives | Impact T1486 | 9f2c1a7e4b8d0c55 -> Pyramid 1: Hash values
Hardest indicator to change: powershell.exe -enc (T1059.001)
Hash-only blocks: 1 of 5 events
TTP path still open: True
pytest -v: 2 passed
```

### Why the Naive Check Fails

Blocking the ransomware hash removes one file, but the attacker can change the file. The phishing domain, the encoded PowerShell behavior, the Run key, and the command-and-control address can still be used. A detection on the behavior is harder for the attacker to abandon.

## Stage 1 — Lesson 4: Ethics, Legal Boundaries, and Rules of Engagement (2027)

This lesson runs completely offline. It needs no Azure trial and no internet connection. Open the cloned course repository in Visual Studio Code, then use the integrated terminal.

### Copy-Pasteable Commands (Run in the VS Code Integrated Terminal)

```bash
# 1. Confirm the cloned repository, then enter the Lesson 4 lab
git remote -v && git log -1 --oneline && ls
cd stages/stage-01/lesson-04 && pwd && ls -la

# 2. Sign the seven required rules of engagement
python3 sign_roe_checklist.py

# 3. Classify each sample as synthetic, public, or restricted
python3 classify_sample_data.py

# 4. Failure-first check: what an unrestricted upload would do
python3 show_restricted_upload_gap.py

# 5. Verify the checklist and the restricted samples
pytest -v
```

### What the Lab Data Contains (`sample_data.json`)

Five samples for Northstar Meridian Logistics. Synthetic and public samples may enter the lab. Restricted samples stay out.

| Sample | File | Classification | Lab decision |
|---|---|---|---|
| S1 | synthetic_signin_events.json | synthetic | allowed in lab |
| S2 | nist_csf_2_public_excerpt.txt | public | allowed in lab |
| S3 | employer_vpn_logs.csv | restricted | blocked from lab |
| S4 | client_mailbox_export.pst | restricted | blocked from lab |
| S5 | recorded_lab_alert.json | synthetic | allowed in lab |

### Line-by-Line Explanation: `sign_roe_checklist.py`

- **`load`:** Reads `roe_checklist.json` beside the script, so the checklist is found even if the terminal starts in another folder.
- **The rule loop:** Prints each rule identifier, whether it is required, and the rule text. ROE-01 through ROE-07 cover authorization, isolated attack simulation, third-party systems, sample data, approval gates, chain of custody, and responsible disclosure.
- **`missing`:** Collects any required rule whose flag is not true. If that list is not empty, the script prints the unsigned identifiers and stops with exit code 1.
- **The signed line:** Prints `Signed by Lab Analyst: 7 of 7 required rules accepted` only when every required rule is accepted, then states that lab authorization is the isolated course lab only.

### Line-by-Line Explanation: `classify_sample_data.py`

- **`ALLOWED`:** The set of classifications that may enter the lab: synthetic and public.
- **`classify`:** Returns the stored classification and raises an error for an unknown label, so a misspelled class cannot be treated as allowed.
- **The sample loop:** Counts each class and prints `allowed in lab` or `blocked from lab`.
- **The counts line:** Reports synthetic 2, public 1, and restricted 2.

### Line-by-Line Explanation: `show_restricted_upload_gap.py`

- **`restricted`:** Keeps only samples classified as restricted.
- **The printed gap:** Names the employer VPN log and the client mailbox export that an unrestricted upload would copy into the lab.
- **`Restricted samples blocked`:** Reports 2 of 5.
- **`ROE-04`:** Names the rule that an unrestricted upload would break: use synthetic or pre-recorded sample data only.

### Verified Output

```text
Signed by Lab Analyst: 7 of 7 required rules accepted
Lab authorization: isolated course lab only
S1 synthetic_signin_events.json | synthetic | allowed in lab
S2 nist_csf_2_public_excerpt.txt | public | allowed in lab
S3 employer_vpn_logs.csv | restricted | blocked from lab
S4 client_mailbox_export.pst | restricted | blocked from lab
S5 recorded_lab_alert.json | synthetic | allowed in lab
Counts: synthetic 2, public 1, restricted 2
Restricted samples blocked: 2 of 5
Rule broken by unrestricted upload: ROE-04
pytest -v: 2 passed
```

### Why the Naive Upload Fails

Treating every file as safe to upload would copy a real employer VPN log and a real client mailbox export into the practice lab. Those files can identify real people. The classification check blocks them before they enter the lab, which is what ROE-04 requires.
