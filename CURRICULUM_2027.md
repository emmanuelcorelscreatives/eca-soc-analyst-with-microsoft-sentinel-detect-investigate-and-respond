# SOC Analyst with Microsoft Sentinel 2027: Detect, Investigate and Respond — Official 2027 Curriculum

**Status:** Approved 2027 Curriculum (Udemy Course ID: `7543551` — Tier 2 pricing; 93 lessons across 10 stages, $0 lab cost).
**Priority list entry:** #3 (Tier 1, technical), repo `emmanuelcorelscreatives/eca-soc-analyst-with-microsoft-sentinel-detect-investigate-and-respond`.
**Prepared:** 2026-12-31 (WAT). All sources accessed 2026-12-31.
**Instructor:** Emmanuel Corels (Emmanuel Corels Academy)

---

## 1. Course identity

| Item | Proposal |
|---|---|
| **Course title** | **SOC Analyst with Microsoft Sentinel 2027: Detect, Investigate and Respond** |
| **Subtitle** | Hands-on security operations in the Microsoft Defender portal: KQL, data connectors, detection engineering, incident investigation, threat hunting, SOAR automation, the Sentinel data lake and AI-assisted analysis with GitHub Copilot and the Sentinel MCP server, aligned to SC-200 and MITRE ATT&CK |
| **Level** | Beginner-to-intermediate (security fundamentals help; no prior SIEM experience required) |
| **Format** | 10 stages, **93 lessons** (92 hands-on plus one short conceptual Security Copilot lesson), 6 stage projects, a 5-part end-to-end capstone, plus a 10+ minute Course Introduction built last |
| **Certification alignment** | Microsoft Exam SC-200: Microsoft Security Operations Analyst (skills outline "as of January 19, 2027", page last updated 2026-12-22) |
| **Lab cost** | **$0** out of pocket for Emmanuel Corels and for learners: Azure free account ($200 credit, 30 days), Sentinel free trial (31 days), Microsoft 365 E5 free trial (25 licenses, 1 month) and GitHub Copilot Free. See section 6.1. This refers to lab costs; Udemy course pricing is separate. |
| **Project thread** | One fictional organization (a made-up company with synthetic identities and hostnames) whose Microsoft Sentinel workspace is onboarded to the Defender portal; students grow it from first log source to a measured, automated SOC |

### Audience
- Aspiring and junior (Tier 1) SOC analysts who need job-ready Sentinel and KQL skills.
- Tier 1 analysts moving to Tier 2 investigation, and IT/help-desk or sysadmin staff moving into security operations.
- Analysts trained on Splunk or QRadar who need Microsoft Sentinel, especially now that Sentinel runs in the Microsoft Defender portal.
- SC-200 candidates who want hands-on labs behind each skills area.

### Prerequisites
- Basic Windows and Linux command-line familiarity, and basic networking (IP addresses, DNS, ports).
- Basic security vocabulary (malware, phishing, authentication). Everything else is taught from scratch.
- An Azure free account, a Microsoft 365 E5 free trial, a free GitHub account for GitHub Copilot Free, and a computer that can run a browser, VS Code and local isolated lab VMs. Read section 6.1 before starting any trial.

### Outcomes
By the end of the course, students can:
1. Operate Microsoft Sentinel in the Microsoft Defender portal (unified SIEM + XDR) and explain the March 31, 2027 end of Azure-portal support.
2. Write KQL for triage, investigation and hunting, including joins, parsing, aggregation, time-series baselining and reusable functions.
3. Connect data sources with Windows Security Events via AMA, Syslog/CEF via AMA, Azure activity, custom tables and CCF concepts, and normalize with ASIM.
4. Choose data tiers and table plans, use summary rules, and measure and control ingestion cost.
5. Engineer, tune and document detections: scheduled, NRT, anomaly, threat intelligence and custom detection rules, watchlists, Sigma and content as code, mapped to MITRE ATT&CK.
6. Triage alerts and investigate incidents across identity, endpoint, email, cloud and Microsoft 365, including multi-stage attacks, case management and incident reporting.
7. Use threat intelligence and UEBA (anomalies and behaviors) to enrich and prioritize.
8. Plan and run hypothesis-driven hunts (PEAK, TaHiTI), use the data lake, notebooks, graphs and the Sentinel MCP server, and turn hunts into detections.
9. Automate response with automation rules and Logic Apps playbooks, with human approval for disruptive actions.
10. Report SOC metrics (MTTD, MTTR, false-positive rate), use GitHub Copilot agent mode with the Sentinel MCP server and verify its output, explain Security Copilot's capabilities and billing, and understand MSSP and SIEM-migration scenarios.

---

## 2. Recommended lesson count and justification

**Recommendation: 93 lessons in 10 stages.** This sits inside the 60–100 range the brief allows, and it is justified by four things:

1. **Breadth of the SC-200 outline (as of January 19, 2027).** It has three domains: *Manage a security operations environment* (40–45%), *Respond to security incidents* (35–40%) and *Perform threat hunting* (20–25%). It covers Sentinel plus Defender XDR, Defender for Endpoint, Defender for Office 365, Defender for Cloud, Defender for Cloud Apps, Defender for Identity, Microsoft Entra ID and Microsoft Purview, and newer items such as case management, agentic AI / Security Copilot, hunting graphs and blast radius, Sentinel graph, data lake KQL jobs, summary rule tables, and notebooks including the Sentinel MCP Server. Covering that without rushing needs dedicated lessons.
2. **Academy depth standards (#67, #68).** Lessons are unhurried multi-minute lectures that explain why each step exists and how each query, rule or playbook works line by line. The "never over-condense" pacing rule argues for more, narrower lessons rather than fewer dense ones.
3. **2025–2026 platform change.** The Defender-portal move, the data lake, UEBA behaviors, graphs, MCP, Security Copilot agents and the SIEM migration tool are all new ground that older Sentinel courses do not cover (see section 9).
4. **Job alignment.** Tier 1 postings emphasize alert triage, monitoring and escalation; Tier 2 postings emphasize investigation, log correlation, containment and SIEM proficiency (Splunk, Microsoft Sentinel, QRadar), applied MITRE ATT&CK, and Python/PowerShell scripting (KORE1 SOC analyst template, 2026). The course therefore gives triage, investigation, detection and automation each their own stage, and adds projects.

For comparison, the Docker and Kubernetes 2027 course on the priority list is planned at 103 lessons, and AI Agents 2027 shipped 48. The zero-cost revision keeps **93 lessons**: GitHub Copilot agent mode with the Sentinel MCP server takes over the hands-on AI work, and Lesson 84 remains as the single short conceptual Security Copilot lesson.

**Optional trim list (93 → 88 lessons):**
- Merge Lessons 22 and 23 (custom logs and the Codeless Connector Framework).
- Merge Lessons 43 and 44 (Tier 1 triage and incident classification, including false positives).
- Merge Lessons 59 and 60 (UEBA anomalies and UEBA behaviors).
- Merge Lessons 81 and 82 (workbooks and SOC metrics).
- Merge Lessons 85 and 87 (multi-workspace operations and cost optimization at scale).

Going below about 75 would force condensing KQL or investigation.

---

## 3. Academy standards applied to this curriculum

- **2027 titles:** every lesson title carries 2027 in its published form ("Lesson N: <title> (2027)"); the course title includes 2027.
- **Stages, projects, capstone:** 10 stages; stage projects at the end of Stages 2, 4, 5, 6, 7 and 8; a 5-part capstone in Stage 10; Course Introduction built last.
- **Stage finales:** each project lesson includes a `challenge/` + `solution/` mini-challenge and a 1-page PDF cheat sheet.
- **Commands & Explanations guide:** the repo ships `COMMANDS_AND_EXPLANATIONS.md` (KQL, CLI, portal steps, Sigma, playbook definitions), linked at the top of `README.md`, plus a text-selectable PDF attached to Section 1 / Lecture 1 on Udemy. Narration explains how and why each query clause, rule setting and playbook step works, contrasting naive vs tuned versions.
- **VS Code rule (new courses, 2026-12-31):** repo and project work is shown in VS Code with the file tree, the open file and the integrated terminal together (prompt `corels@ecacademy-lab`), for example the KQL query pack, Sigma rules, content-as-code YAML, notebooks and lab scripts. Lesson 5 or 6 shows cloning and opening the repo in VS Code. Standalone terminals are used only for installs and environment setup (AMA/forwarder setup, Atomic Red Team install).
- **Unhurried depth, analogies, failure-first demos, Pause & Predict, Production Reality Check**, verified captions, and a companion 9:16 Short per lesson.
- **New Udemy course:** Tier 2 pricing and a matching Content Opportunity if one exists (applies only when the course is created).

---

## 4. Stage summary

| Stage | Lessons | Focus |
|---:|---|---|
| 1 | 1–7 | SOC roles and tiers, NIST CSF 2.0 / SP 800-61 Rev. 3 / SOC-CMM, Kill Chain / ATT&CK v20 / Pyramid of Pain / D3FEND, ethics, lab and cost setup, Sentinel in the Defender portal, RBAC |
| 2 | 8–15 | KQL from basics to reusable functions; **Project 1** KQL triage query pack |
| 3 | 16–28 | Training Lab sample data, AMA/DCR, WEF, Syslog/CEF via AMA, Azure activity, custom tables, CCF, ASIM, tiers/retention, summary rules, filtering/splitting, Content hub, SOC optimization |
| 4 | 29–41 | Analytics rule types, scheduled/NRT/anomaly/TI rules, custom detections, watchlists, ATT&CK coverage, tuning, Sigma, repositories/content as code; **Project 2** detection pack |
| 5 | 42–55 | Incident queue, Tier 1 triage, false positives, incident graph and blast radius, identity/endpoint/email/cloud/M365 investigations, multi-stage attacks, case management, IR per NIST, response actions; **Project 3** investigation pack |
| 6 | 56–61 | Threat intelligence, STIX 2.1 tables, indicator matching, UEBA anomalies and behaviors; **Project 4** TI + UEBA enrichment |
| 7 | 62–73 | PEAK/TaHiTI hunting, hunts and bookmarks, identity/endpoint/network hunts, Atomic Red Team simulation, data lake KQL jobs, notebooks and MCP, graphs, federation, hunt-to-detection; **Project 5** hunt report |
| 8 | 74–80 | Automation rules, Logic Apps playbooks, enrichment/notification, approval-gated response, account-naming change, drafting playbooks with GitHub Copilot + Sentinel MCP; **Project 6** SOAR workflow |
| 9 | 81–88 | Workbooks, SOC metrics, GitHub Copilot + Sentinel MCP, one conceptual Security Copilot overview, MSSP/multi-tenant, SIEM migration, cost at scale, detection engineering lifecycle |
| 10 | 89–93 | **Capstone** in five parts: environment and data health, detections, simulated attack triage/investigation/hunt, response and automation, metrics/runbook/handover |

---

## 5. Lesson-by-lesson table

SC-200 column = domain and skill area from the outline "as of January 19, 2027". ATT&CK column = representative Enterprise technique(s) the lesson detects, investigates or simulates (IDs are stable ATT&CK identifiers; verify names against ATT&CK v20.2 at build time). "—" = not technique-specific.

**Access markers in the lab column:** **[E5 trial]** = live work uses the Microsoft 365 E5 free trial. **[Sample data / guided walkthrough]** = the feature is taught without creating the paid resource. Unmarked labs use the Azure free account and Sentinel free trial, or no cloud at all. Every AI-assisted lab ends with the learner verifying the output against the query, raw logs or code.

## Stage 1: SOC Foundations, Ethics & Sentinel Platform Orientation (Lessons 1–7)

Understand the SOC analyst role and industry frameworks, set ethics and cost guardrails, and get oriented in Microsoft Sentinel in the Microsoft Defender portal.

| # | Lesson (2027) | Objective | Hands-on lab | Tools | SC-200 domain / skill | ATT&CK |
|---:|---|---|---|---|---|---|
| 1 | What a SOC Analyst Does in 2027: Tiers, Shifts, Playbooks & the Detect-Investigate-Respond Loop | Explain SOC roles (Tier 1 triage, Tier 2 investigation, Tier 3 hunting/detection engineering) and where Sentinel fits | Map a sample alert's journey from log to closure on a workflow diagram; review a sample Tier 1 job description | Defender portal (tour), course repo | Foundations (all domains) | — |
| 2 | Security Operations Frameworks: NIST CSF 2.0, NIST SP 800-61 Rev. 3, SOC-CMM & Incident Lifecycle | Place SOC work inside CSF 2.0 functions and the Rev. 3 lifecycle (Govern/Identify/Protect prepare; Detect/Respond/Recover respond) | Build an incident-lifecycle map for a fictional company and tag each SOC task to a CSF function | NIST publications, 2D diagrams | Foundations | — |
| 3 | Attacker Models: Cyber Kill Chain, MITRE ATT&CK v20, Pyramid of Pain & MITRE D3FEND | Use attacker and defender models to reason about detections and indicator durability | Map a sample phishing-to-ransomware story onto Kill Chain stages and ATT&CK tactics; rank indicators on the Pyramid of Pain | ATT&CK Navigator (web), D3FEND matrix | Configure detections: MITRE ATT&CK coverage | T1566, T1059 |
| 4 | Ethics, Legal Boundaries & Rules of Engagement for SOC Labs | Set the authorization, privacy and evidence-handling rules every lab follows | Sign a lab rules-of-engagement checklist; classify sample data as synthetic, public or restricted | Course repo checklist | Foundations | — |
| 5 | Lab Environment: Azure Free Account, Sentinel & Microsoft 365 E5 Trials, Cost Guardrails & Training Lab | Create a $0 lab with the Azure free account, Sentinel free trial and Microsoft 365 E5 free trial | In one Entra tenant, start the Microsoft 365 E5 trial, assign licenses to synthetic users and turn off recurring billing; start the Azure free account; create the resource group, $20 budget with alerts and a 1 GB daily ingestion cap; review the Training Lab README in VS Code | Microsoft 365 admin center, Azure portal, Azure Cost Management, VS Code | Configure the Sentinel SIEM and platform | — |
| 6 | Microsoft Sentinel in the Microsoft Defender Portal: Unified SecOps & the March 31, 2027 Azure-Portal Retirement | Navigate Sentinel in the Defender portal and know what moved where from the Azure portal | Onboard a Log Analytics workspace to Sentinel, connect it to the Defender portal in the same E5 trial tenant, enable the data lake tier for a few small tables, and tour Overview, Incidents, Advanced hunting and Content hub | Azure portal, Defender portal | Configure the Sentinel SIEM and platform | — |
| 7 | Roles, Permissions & Least Privilege: Sentinel RBAC, Unified Defender RBAC & Row-Level Scoping | Assign least-privilege roles for analysts, responders and engineers | Assign Sentinel Reader/Responder/Contributor to lab test users; review scoping (row-level RBAC, preview) | Azure portal IAM, Defender permissions | Configure the Sentinel SIEM and platform: roles | T1078 |

## Stage 2: KQL for SOC Analysts (Lessons 8–15)

Learn Kusto Query Language from first filters to reusable functions, ending in Project 1, a documented triage query pack.

| # | Lesson (2027) | Objective | Hands-on lab | Tools | SC-200 domain / skill | ATT&CK |
|---:|---|---|---|---|---|---|
| 8 | KQL Foundations: Tables, where, project, sort, take & Time Ranges | Write first queries against lab tables | Query sample sign-in and security events; filter, select columns, sort | Advanced hunting / Logs, VS Code Kusto extension (optional) | Perform threat hunting: KQL | — |
| 9 | Filtering Text & Logic: has vs contains, in, startswith, matches regex & Case Sensitivity | Choose correct string operators for performance and accuracy | Compare has/contains on process command lines; build regex filters | Advanced hunting | Perform threat hunting: KQL | T1059 |
| 10 | Calculated Columns & Parsing: extend, parse, split, extract & Dynamic JSON Fields | Turn raw strings and JSON into usable columns | Parse Syslog messages and JSON AdditionalExtensions from CEF | Advanced hunting | Perform threat hunting: KQL | — |
| 11 | Aggregation: summarize, count, dcount, arg_max, bin & make-series | Summarize events to find spikes and rare values | Count failed logons per account per hour; chart with render | Advanced hunting | Perform threat hunting: KQL | T1110 |
| 12 | Combining Data: join Kinds, union, lookup & the Dangers of Duplicated Rows | Correlate tables correctly and avoid join fan-out | Join sign-ins to a watchlist; union firewall and proxy logs | Advanced hunting | Perform threat hunting: KQL | — |
| 13 | Time Analysis & Baselining: ago, datetime, bin, Series Functions & Anomaly Spotting | Build time-based baselines and detect deviations | Build an hourly baseline of logons and flag outliers with series_decompose_anomalies | Advanced hunting | Perform threat hunting: KQL | T1078 |
| 14 | Reusable KQL, Functions & Natural-Language Queries with GitHub Copilot and the Sentinel MCP Server | Write readable, reusable, efficient queries and verify KQL drafted from natural language | Create a saved function for failed-logon enrichment and measure query time. Add the Sentinel MCP data exploration server (https://sentinel.microsoft.com/mcp/data-exploration) in VS Code with at least the Security Reader role; ask GitHub Copilot agent mode to turn a plain-English question into KQL; review and rerun the query manually | Advanced hunting, VS Code, GitHub Copilot agent mode, Sentinel MCP | Perform threat hunting: KQL | — |
| 15 | Project 1 — Analyst KQL Query Pack: Build, Test & Document 15 Triage Queries | Deliver a documented query pack for Tier 1 triage | Write, test and commit 15 queries with explanations in VS Code; stage mini-challenge | Advanced hunting, VS Code, Git | Perform threat hunting: KQL | T1110, T1078 |

## Stage 3: Data Collection, Normalization, Tiers, Cost & Content (Lessons 16–28)

Connect Windows, Linux/Syslog, CEF, Azure and custom sources with AMA/DCR and CCF, normalize with ASIM, and manage tiers, summary rules, cost and Content hub solutions.

| # | Lesson (2027) | Objective | Hands-on lab | Tools | SC-200 domain / skill | ATT&CK |
|---:|---|---|---|---|---|---|
| 16 | Data Connectors Explained: Choosing Connectors by Source, Method & Cost | Select the right connector for Microsoft, Azure and third-party sources | Review the connector catalog and map fictional company sources to connectors | Defender portal Data connectors | Ingest data: select connectors | — |
| 17 | Deploy the Microsoft Sentinel Training Lab Solution & Explore Pre-Recorded Multi-Vendor Data | Load safe sample data (CrowdStrike, Palo Alto, Okta, AWS) for the course | Deploy the Training Lab solution, leaving its optional custom-detection identity empty; inventory tables and time ranges; confirm the sample data is available in the data lake tier for later MCP labs | Content hub, Advanced hunting | Ingest data | — |
| 18 | Windows Security Events via AMA & Data Collection Rules | Collect Windows security events with AMA and DCRs | Create one small Windows lab VM for the AMA, Defender for Endpoint and Atomic Red Team lessons; create a DCR for Windows Security Events via AMA; verify SecurityEvent; deallocate the VM after the session | Azure portal, Windows VM, AMA | Ingest data: Windows Security Events via AMA, DCRs | T1110 |
| 19 | Windows Event Forwarding (WEF) Planning & Windows Event IDs Every Analyst Must Know | Plan WEF collection and interpret key event IDs (4624, 4625, 4688, 4720, 4732) | Configure a lab WEF scenario or review recorded events; build an event-ID cheat sheet | Windows Event Viewer, Advanced hunting | Ingest data: WEF | T1136, T1098 |
| 20 | Syslog via AMA & CEF via AMA: Linux Forwarders, Facilities & Firewall Logs | Ingest Linux syslog and CEF appliance logs through a forwarder | Deploy one small Linux forwarder VM with AMA; send sample syslog/CEF with logger; query Syslog and CommonSecurityLog | Linux VM, AMA, DCR | Ingest data: Syslog/CEF via AMA | T1046 |
| 21 | Azure Activity Logs & Diagnostic Settings via Azure Policy | Collect Azure control-plane activity | Enable Azure Activity connector/diagnostic settings; query AzureActivity | Azure portal | Ingest data: Azure activity | T1098.003 |
| 22 | Custom Log Tables & the Logs Ingestion API | Ingest custom application logs into custom tables | Create a custom table and DCR; upload synthetic JSON logs | Azure portal, CLI/VS Code | Ingest data: custom log tables | — |
| 23 | Codeless Connector Framework (CCF) & the VS Code Connector Builder Agent | Understand how SaaS pull/push codeless connectors are built | Inspect a sample CCF connector definition in VS Code. **[Sample data / guided walkthrough]** VS Code connector builder agent (preview): review its purpose and a sample definition in documentation; no live use | VS Code, Content hub | Ingest data | — |
| 24 | Normalization with ASIM: Query-Time & Ingest-Time Parsers | Query across vendors with normalized schemas | Use _Im_Authentication and _Im_NetworkSession parsers across Okta, AWS and firewall data | Advanced hunting | Perform threat hunting: KQL | T1110, T1078 |
| 25 | Data Tiers, Table Plans & Retention: Analytics, Basic, Auxiliary/Lake & the Data Lake Tier | Choose tiers for primary vs secondary security data and manage retention | Inspect table plans and retention in Table management; enable the data lake tier only for a small set of lab tables; compare query behavior | Defender portal Table management | Configure platform: data retention (Analytics, Data lake, XDR tiers) | — |
| 26 | Summary Rules: Aggregating Verbose Logs into Analytics Tables | Use summary rules to keep summaries queryable and cut cost | Create a summary rule over firewall logs; query the summary table | Defender portal Summary rules | Perform threat hunting: summary rule tables | — |
| 27 | Ingestion-Time Filtering & Splitting Between Tiers; Cost Analysis with the Usage Table | Route noisy data and measure ingestion cost drivers | Create a split/filter transformation (preview) where available; query Usage; set budget alerts | Defender portal, Cost Management | Configure platform: SOC optimization | — |
| 28 | Content Hub Solutions, Updates & SOC Optimization Recommendations | Install and maintain out-of-the-box content and act on optimization recommendations | Install solutions (e.g., Windows Security Events, UEBA Essentials); review SOC optimization | Content hub | Configure platform: SOC optimization | — |

## Stage 4: Detection Engineering (Lessons 29–41)

Build and tune analytics rules, NRT, anomaly, TI and custom detections, use watchlists and ATT&CK coverage, write Sigma and manage detections as code, ending in Project 2.

| # | Lesson (2027) | Objective | Hands-on lab | Tools | SC-200 domain / skill | ATT&CK |
|---:|---|---|---|---|---|---|
| 29 | Analytics Rule Types: Scheduled, NRT, Anomaly, Microsoft Security, Threat Intelligence, Fusion & ML | Know each rule type, its timing and limits | Tour Analytics rule templates; compare rule types in a table | Defender portal Analytics | Configure detections: analytics rules | — |
| 30 | Building a Scheduled Analytics Rule: Query, Schedule, Lookback, Threshold & Alert Details | Create a scheduled rule end to end | Create a brute-force rule on failed sign-ins; test with sample data | Analytics wizard | Configure detections | T1110 |
| 31 | Entity Mapping, Custom Details & Alert Grouping into Incidents | Map entities so investigations and graphs work; control alert grouping | Add entity mappings and custom details; configure event grouping and incident grouping | Analytics wizard | Configure detections | T1078 |
| 32 | Near-Real-Time (NRT) Rules & When to Use Them | Use NRT rules for high-priority, low-latency detections and know their limits | Create an NRT rule for a privileged group change | Analytics wizard | Configure detections: NRT | T1098 |
| 33 | Anomaly Rules & Machine-Learning Detections | Configure built-in anomaly detections and interpret their scores | Enable and tune an anomaly rule; review anomalies in logs | Analytics > Anomalies | Configure detections: anomalies | T1078 |
| 34 | Threat Intelligence Analytics Rule & Indicator Matching | Generate alerts when logs match threat indicators | Enable the TI map analytics rules; match sample indicators | Analytics, Threat intelligence | Configure detections: TI rules; Ingest TI | T1071 |
| 35 | Custom Detection Rules in Microsoft Defender & Choosing Between Custom Detections and Analytics Rules | Create custom detections and understand Microsoft's guidance on them | **[E5 trial]** Create a custom detection from an advanced hunting query with frequency and actions in the E5 trial tenant. **[Sample data / guided walkthrough]** Implement the same detection as a Sentinel scheduled analytics rule, which also serves learners outside the E5 trial | Defender portal custom detections | Configure detections: custom detection rules | T1059 |
| 36 | Watchlists: Reference Data for Detections, Hunting & Response | Enrich and filter with watchlists | Upload a CSV watchlist of high-value assets and terminated users; use _GetWatchlist in a rule | Watchlists, Advanced hunting | Configure detections | T1078 |
| 37 | MITRE ATT&CK Coverage Matrix: Mapping Rules to Tactics & Finding Gaps | Assess detection coverage and prioritize gaps | Tag rules with tactics/techniques; review coverage matrix; export gap list | MITRE ATT&CK page | Configure detections: MITRE coverage | — |
| 38 | Detection Tuning: Thresholds, Allow-Lists, Suppression & False-Positive Analysis | Reduce noise without losing coverage | Tune the Training Lab port-scan rule threshold and time window; document tuning decisions | Analytics, Advanced hunting | Configure detections; Defender XDR alert tuning | T1046 |
| 39 | Sigma Rules & Detection-as-Code: Writing Portable Detections and Converting to KQL | Write Sigma rules and convert them to Sentinel queries | Author a Sigma rule in VS Code; convert with sigma-cli to KQL; validate | VS Code, sigma-cli, Git | Configure detections | T1059.001 |
| 40 | Content as Code: Sentinel Repositories with GitHub/Azure DevOps & Custom Detections as Code | Manage detections in source control with review and CI | Connect a GitHub repo (Repositories); deploy a Sentinel analytics rule from source control; review API version requirements. **[E5 trial]** Also deploy one custom detection as code; the Sentinel analytics rule remains the required path | GitHub, VS Code, Defender portal Repositories | Configure detections | — |
| 41 | Project 2 — Detection Pack: 8 ATT&CK-Mapped Rules, Sigma Sources, Tuning Log & Coverage Report | Deliver a reviewed detection pack with coverage and tuning evidence | Build, test, tune and commit rules. Ask GitHub Copilot agent mode to use the Sentinel MCP server to inspect lab data and draft one more detection; verify it line by line against positive and benign test events before committing; stage mini-challenge | VS Code, Git, Analytics, GitHub Copilot agent mode, Sentinel MCP | Configure detections | T1110, T1078, T1059, T1098 |

## Stage 5: Alert Triage, Incident Investigation & Response (Lessons 42–55)

Run Tier 1 triage and Tier 2 investigation across identity, endpoint, email, cloud and Microsoft 365, manage cases, and respond per NIST SP 800-61 Rev. 3, ending in Project 3.

| # | Lesson (2027) | Objective | Hands-on lab | Tools | SC-200 domain / skill | ATT&CK |
|---:|---|---|---|---|---|---|
| 42 | The Incident Queue: Severity, Status, Ownership, Tags & Unified SIEM + XDR Incidents | Work the unified incident queue efficiently | Triage sample incidents; assign, tag, set status and severity. **[E5 trial]** View the unified queue with Defender XDR enabled in the E5 trial tenant | Defender portal Incidents | Respond: Sentinel incidents | — |
| 43 | Tier 1 Alert Triage Method with GitHub Copilot & Sentinel MCP: Validate, Scope, Classify, Escalate or Close | Apply a repeatable triage method, compare AI-assisted triage with manual findings, and write triage notes | Triage 5 sample alerts manually with a triage checklist; ask GitHub Copilot agent mode with the Sentinel MCP server to summarize the same alerts from lab data; compare both, record verdicts and note any AI error | Incidents, Advanced hunting, VS Code, GitHub Copilot agent mode, Sentinel MCP | Respond: Sentinel incidents | T1110 |
| 44 | False Positives, Benign True Positives & Classification Reasons | Classify incidents correctly and feed tuning | Classify sample incidents with reasons; log false positives for tuning | Incidents | Respond: Sentinel incidents | — |
| 45 | Investigating Incidents: Attack Story, Incident Graph, Entities & Blast Radius | Use the incident graph and entity pages to find scope and root cause | Investigate a multi-stage incident and pivot on user and device entities. **[E5 trial]** Explore the incident graph and blast radius. **[Sample data / guided walkthrough]** If blast radius or Exposure Management data is absent, follow the guided walkthrough on the Training Lab incident | Incident page, entity pages | Respond: complex attacks | T1021 |
| 46 | Identity Investigations: Entra ID Sign-ins, Risky Users & Compromised Accounts | Investigate suspicious sign-ins and account compromise | **[E5 trial]** Generate and review sign-in activity for synthetic E5 test users. **[Sample data / guided walkthrough]** Analyze synthetic sign-in logs for impossible travel and MFA fatigue patterns | Incidents, Advanced hunting | Respond: compromised identities (Entra ID) | T1078, T1621 |
| 47 | Endpoint Investigations: Defender for Endpoint Device Timeline, Evidence & Live Response | Investigate device activity and collect evidence | **[E5 trial]** Onboard the isolated lab Windows VM to Defender for Endpoint; run a harmless Atomic Red Team test; review the device timeline, collect an investigation package and try read-only Live Response checks on that VM only | Defender for Endpoint | Respond: Defender for Endpoint | T1059, T1105 |
| 48 | Email & Collaboration Threats: Microsoft Defender for Office 365 Investigations | Investigate phishing and malicious email incidents | **[E5 trial]** Send a harmless test message between synthetic test mailboxes and review it in Defender for Office 365. **[Sample data / guided walkthrough]** Investigate phishing and remediation with synthetic email records and a guided walkthrough; never send real phishing | Defender for Office 365 | Respond: Defender for Office 365 | T1566 |
| 49 | Cloud & SaaS Investigations: Defender for Cloud, Defender for Cloud Apps & Microsoft Defender for Identity | Investigate cloud workload, SaaS and on-prem identity alerts | **[E5 trial]** Explore Defender for Identity and Defender for Cloud Apps in the E5 trial tenant. **[Sample data / guided walkthrough]** Correlate synthetic identity, SaaS and Defender for Cloud alerts with Sentinel incidents; paid Defender for Cloud plans are a guided walkthrough only | Defender portal | Respond: Defender for Cloud / Cloud Apps / Identity | T1078.004 |
| 50 | Microsoft 365 Activity Investigations: Purview Audit, Content Search & Microsoft Graph Activity Logs | Investigate user activity in Microsoft 365 | **[E5 trial]** Create a harmless inbox rule and a test file access with synthetic users, then query Purview Audit. **[Sample data / guided walkthrough]** Cover Content search in eDiscovery and Microsoft Graph activity logs with sample records and a guided walkthrough | Purview, Advanced hunting | Investigate Microsoft 365 activities | T1114, T1098 |
| 51 | Multi-Stage, Multi-Domain & Lateral Movement Investigations | Trace an attack across identity, endpoint, email and cloud | Reconstruct the Training Lab attack chain across sources | Incident graph, Advanced hunting | Respond: complex attacks | T1021, T1078 |
| 52 | Case Management: Tasks, Evidence, Activity History & Collaboration | Manage response work in cases | Create a case, add tasks and evidence, record activity | Defender portal case management | Respond: case management | — |
| 53 | Incident Response per NIST SP 800-61 Rev. 3: Containment, Eradication, Recovery & Lessons Learned | Apply response phases and document decisions | Write an incident report and lessons-learned entry for a sample incident | Incident report template, VS Code | Respond: Sentinel incidents | T1486 |
| 54 | Response Actions & Automatic Attack Disruption | Understand containment actions and automated disruption, and their approval needs | **[E5 trial]** Isolate and then release the isolated lab endpoint onboarded to Defender for Endpoint. **[Sample data / guided walkthrough]** Review automatic attack disruption through synthetic records and Microsoft documentation | Defender portal | Respond: attack disruption; automation | T1486 |
| 55 | Project 3 — Tier 1/Tier 2 Incident Investigation Pack: Triage Notes, Timeline, Verdict & Report | Deliver a complete investigation of a simulated incident | Investigate, document timeline, classify and report; stage mini-challenge | Incidents, Advanced hunting, VS Code | Respond to security incidents | T1566, T1059, T1078 |

## Stage 6: Threat Intelligence & UEBA (Lessons 56–61)

Ingest and match threat intelligence (STIX 2.1 tables) and use UEBA anomalies and the behaviors layer, ending in Project 4.

| # | Lesson (2027) | Objective | Hands-on lab | Tools | SC-200 domain / skill | ATT&CK |
|---:|---|---|---|---|---|---|
| 56 | Threat Intelligence Fundamentals: IOCs, TTPs, STIX 2.1 & TAXII | Understand intelligence types and sharing standards | Inspect STIX objects; review TI sources | Threat intelligence > Intel explorer | Perform threat hunting: interpret TI | — |
| 57 | Ingesting & Managing Threat Intelligence: Connectors, Upload API, ThreatIntelIndicators & ThreatIntelObjects | Bring indicators into Sentinel and manage them | Create synthetic indicators manually using documentation IP addresses and example domains; query ThreatIntelIndicators. **[Sample data / guided walkthrough]** Premium Microsoft threat intelligence is shown only as a guided walkthrough | Defender portal TI | Ingest data: threat indicators | — |
| 58 | Indicator Matching, Enrichment & TI Export over TAXII | Match indicators to logs and share intelligence | Join indicators with DNS/network logs; review STIX export (preview) | Advanced hunting | Perform threat hunting: TI | T1071 |
| 59 | UEBA: Behavior Profiles, Anomalies, Peer Groups & Risk Scores | Use UEBA to prioritize anomalous users and entities | Enable UEBA and query BehaviorAnalytics/anomaly tables. **[Sample data / guided walkthrough]** Interpret anomalies with synthetic or pre-recorded data if the small lab has not produced a baseline | Defender portal UEBA settings | Configure detections: anomalies | T1078 |
| 60 | UEBA Behaviors Layer: BehaviorInfo, Behaviors Workbook & Linking Behaviors to Incidents | Read normalized behaviors and use them in investigations | Query BehaviorInfo and explore the behaviors workbook. **[Sample data / guided walkthrough]** Use supplied synthetic behavior records and a guided walkthrough if live UEBA behaviors are absent | Advanced hunting, workbooks | Perform threat hunting | T1078, T1021 |
| 61 | Project 4 — Threat Intelligence & UEBA Enrichment with GitHub Copilot Entity Lookup | Enrich incidents with TI and UEBA context | Build enrichment queries and a prioritized entity list. Ask GitHub Copilot agent mode with the Sentinel MCP server to look up one synthetic user and one URL by running time-bounded KQL, with entity analyzer disabled; verify every finding against raw logs; stage mini-challenge | Advanced hunting, VS Code, GitHub Copilot agent mode, Sentinel MCP | Perform threat hunting / Respond | T1078, T1071 |

## Stage 7: Threat Hunting, Attack Simulation, Data Lake, Notebooks & Graphs (Lessons 62–73)

Hunt with PEAK and TaHiTI, simulate safely with Atomic Red Team, and use the data lake, notebooks, MCP, graphs and federation, ending in Project 5.

| # | Lesson (2027) | Objective | Hands-on lab | Tools | SC-200 domain / skill | ATT&CK |
|---:|---|---|---|---|---|---|
| 62 | Threat Hunting Foundations: Hunting vs Alerting, PEAK (Hypothesis, Baseline, Model-Assisted) & TaHiTI 2.0 | Plan hunts with recognized methodologies | Write a hunt charter with hypothesis, scope, data sources and success criteria | Hunt templates, VS Code | Perform threat hunting: hunting queries | — |
| 63 | Hunting in Sentinel: Hunting Queries, Hunts (Preview), Bookmarks & Livestream Retirement Alternatives | Run hunts, bookmark evidence and promote findings | Create a hunt, run queries, bookmark results, create an incident from bookmarks | Defender portal Hunts | Perform threat hunting: hunting queries | T1059 |
| 64 | Hunting Identity Attacks: Password Spray, MFA Fatigue & Anomalous Sign-ins | Hunt credential attacks across identity logs | Hunt for spray patterns and repeated MFA prompts in sample data; ask GitHub Copilot agent mode with the Sentinel MCP server for an alternative hunt, and verify its query and results | Advanced hunting, VS Code, GitHub Copilot agent mode, Sentinel MCP | Perform threat hunting: KQL | T1110.003, T1621 |
| 65 | Hunting Endpoint & Execution: PowerShell, LOLBins, Persistence & Process Trees | Hunt suspicious execution and persistence | Hunt encoded PowerShell and scheduled task creation | Advanced hunting | Perform threat hunting: KQL | T1059.001, T1053 |
| 66 | Hunting Network, Command-and-Control & Exfiltration | Hunt beaconing, rare destinations and data egress | Hunt periodic connections and large outbound transfers in firewall/proxy data | Advanced hunting | Perform threat hunting: KQL | T1071, T1567 |
| 67 | Safe Attack Simulation with Atomic Red Team in an Isolated Lab | Generate known-bad telemetry safely to validate detections | Run selected Atomic tests on an isolated lab VM with snapshots; confirm detections fire; clean up | Isolated Windows/Linux VM, Atomic Red Team, VS Code | Perform threat hunting / detections | T1059.001, T1053.005, T1087 |
| 68 | Microsoft Sentinel Data Lake: KQL Exploration, KQL Jobs & Promoting Data to the Analytics Tier | Query long-term data and schedule KQL jobs | Run small time-bounded lake queries; run one one-time KQL job that aggregates and promotes results; delete any scheduled job before leaving the lesson | Defender portal data lake / advanced hunting | Perform threat hunting: KQL jobs in data lake | — |
| 69 | Notebooks & Jupyter for Hunting: Python, Kqlmagic, Visualization & the Sentinel MCP Server | Use notebooks for advanced analysis and connect to the Sentinel MCP server | Open a sample notebook in local VS Code and run KQL via Python; reuse the GitHub Copilot connection to the Sentinel MCP data exploration collection for a small hunt and verify the results. **[Sample data / guided walkthrough]** Hosted notebook compute and Spark sessions, because of their compute charges | VS Code notebooks, Jupyter | Perform threat hunting: notebooks incl. Sentinel MCP | — |
| 70 | Microsoft Sentinel Graph: Hunting Graphs, Blast Radius & Custom Graphs | Analyze relationships between entities with graphs | Trace entity relationships with KQL on lab data. **[E5 trial]** Explore available incident graph and blast radius views. **[Sample data / guided walkthrough]** Custom graph builds and graph tools that need extra permissions: review a prebuilt relationship dataset and a guided walkthrough; create no Fabric resources | Defender portal graphs | Perform threat hunting: hunting graphs, Sentinel graph | T1021 |
| 71 | Data Federation & Microsoft Fabric for Security Analytics (Sample Data & Guided Walkthrough) | Query external data without moving it | **[Sample data / guided walkthrough]** Join two local synthetic CSV/JSON datasets to show the same enrichment without federation; follow a guided walkthrough of Training Lab exercise 15 and Microsoft documentation. Create no Fabric capacity or ADLS Gen2 storage | Defender portal, Fabric | Perform threat hunting | — |
| 72 | From Hunt to Detection: Drafting Detections with GitHub Copilot & Sentinel MCP; Measuring Hunt Success | Convert validated hunts into durable detections and measure outcomes | Ask GitHub Copilot agent mode with the Sentinel MCP server to draft an analytics rule from the verified hunt; review the KQL, entity mapping and ATT&CK tags, test against positive and benign events, then promote it manually; write the hunt report with metrics | Hunts, Analytics, VS Code, GitHub Copilot agent mode, Sentinel MCP | Perform threat hunting | T1053 |
| 73 | Project 5 — Hypothesis-Driven Threat Hunt Report: Charter, Queries, Evidence, Findings & New Detections | Deliver a complete hunt using PEAK/TaHiTI structure | Execute hunt on lab data incl. Atomic-generated telemetry; stage mini-challenge | Advanced hunting, VS Code, Git | Perform threat hunting | T1059.001, T1071 |

## Stage 8: Automation & SOAR (Lessons 74–80)

Build automation rules and Logic Apps playbooks, including approval-gated response and the 2026 account-naming change, ending in Project 6.

| # | Lesson (2027) | Objective | Hands-on lab | Tools | SC-200 domain / skill | ATT&CK |
|---:|---|---|---|---|---|---|
| 74 | Automation Rules: Triggers, Conditions, Ordering, Tagging, Assignment & Suppression | Automate incident handling without code | Create automation rules to tag, assign and escalate incidents | Defender portal Automation | Configure automation: automation rules | — |
| 75 | Playbooks with Azure Logic Apps: Triggers, Connections, Permissions & Consumption vs Standard | Build a first playbook and grant required roles | Create a Logic App (Consumption) playbook that posts incident details; assign roles; compare with the Standard plan in documentation only | Logic Apps designer | Configure automation: playbooks | — |
| 76 | Enrichment & Notification Playbooks: Teams/Email Alerts, Entity Enrichment & Ticketing Sync | Automate enrichment and notifications | Build a playbook that enriches an IP entity from local threat indicator data and adds the result to the incident. **[E5 trial]** Send test mail notifications only to synthetic test mailboxes. **[Sample data / guided walkthrough]** Paid ticketing integrations such as ServiceNow | Logic Apps | Configure automation: playbooks | — |
| 77 | Response Playbooks with Human Approval & Safe Containment | Automate containment with approval gates | **[E5 trial]** Build an approval-based playbook that disables only a synthetic Microsoft 365 E5 trial test user; re-enable the user during cleanup | Logic Apps, automation rules | Configure automation: playbooks | T1078 |
| 78 | Account Entity Naming Change (July 1, 2026): Fixing Automation Conditions on AccountName & UPN | Update automation logic affected by standardized account naming | Reproduce a failing AccountName equality condition on sample data; fix with prefix/suffix checks | Automation rules, Logic Apps | Configure automation | — |
| 79 | Drafting Playbooks with GitHub Copilot & Sentinel MCP; Playbook Testing, Monitoring & Failure Handling | Draft automation with GitHub Copilot agent mode, review it critically, and monitor runs | Ask GitHub Copilot agent mode with the Sentinel MCP server to inspect a synthetic incident and draft a Logic Apps playbook definition in VS Code; review every permission, condition and action; deploy and test only the verified draft in the lab; inspect run history | VS Code, GitHub Copilot agent mode, Sentinel MCP, Logic Apps | Configure automation: playbooks | — |
| 80 | Project 6 — SOAR Workflow: Automation Rules + Enrichment + Approval-Gated Response Playbook | Deliver an end-to-end automation workflow | Build, test and document automation; stage mini-challenge | Automation, Logic Apps, VS Code | Configure automation | T1110, T1078 |

## Stage 9: SOC Operations, Metrics, AI Assistance, Scale & Migration (Lessons 81–88)

Workbooks, SOC metrics, GitHub Copilot with the Sentinel MCP server, one conceptual Security Copilot overview, MSSP/multi-tenant operations, SIEM migration, cost at scale and the detection lifecycle.

| # | Lesson (2027) | Objective | Hands-on lab | Tools | SC-200 domain / skill | ATT&CK |
|---:|---|---|---|---|---|---|
| 81 | Workbooks: Templates, Custom Visualizations & SOC Dashboards | Build monitoring and reporting workbooks | Create a workbook for sign-in failures and incident trends | Workbooks | Configure platform: workbooks | — |
| 82 | SOC Metrics: MTTD, MTTR, Dwell Time, False-Positive Rate & Analyst Workload | Measure SOC performance from incident data | Compute MTTD/MTTR with KQL from incident timestamps; build a metrics workbook | Advanced hunting, workbooks | Configure platform: workbooks | — |
| 83 | AI-Assisted SOC Work with GitHub Copilot Agent Mode & the Sentinel MCP Server: Triage, Entity Lookup & Hunting | Use an AI agent for triage, entity lookup and hunting, and verify every result before acting | Use GitHub Copilot agent mode connected to the Sentinel MCP data exploration collection to triage a synthetic incident, look up a synthetic entity with KQL and propose a hunt; write an AI-use checklist covering least privilege, untrusted log content and human verification; keep entity analyzer and other SCU-consuming tools disabled | VS Code, GitHub Copilot agent mode, Sentinel MCP | Respond: agentic AI; Perform threat hunting: Sentinel MCP | — |
| 84 | Microsoft Security Copilot: Capabilities, Licensing & Cost (Conceptual Overview) | Describe Security Copilot's incident summaries, guided response, script and file analysis, natural-language KQL and agents, and its licensing model, for SC-200 | **[Conceptual only — no live Security Copilot lab]** Short lecture using Microsoft documentation and official Microsoft Learn screenshots. Security Copilot is included for Microsoft 365 E5/E7 (400 SCU per month per 1,000 paid user licenses, up to 10,000); provisioned SCUs cost $4/hour. Optional written comparison with the GitHub Copilot + MCP workflow | Microsoft Learn documentation and official screenshots | Respond: agentic AI incl. Security Copilot | — |
| 85 | Multi-Workspace, Multi-Tenant & MSSP Operations: Workspace Manager Retirement, Lighthouse & Native MTO | Operate Sentinel across workspaces and tenants | **[Sample data / guided walkthrough]** Use a diagram and two synthetic datasets to show how incidents are separated across workspaces and tenants; review Azure Lighthouse and Defender multitenant management in Microsoft documentation. Create no second workspace or tenant | Defender portal | Configure platform | — |
| 86 | SIEM Migration to Sentinel: Planning, the AI-Powered SIEM Migration Tool, Rule Conversion & Process Updates | Plan and execute a migration from Splunk/QRadar | Plan a migration from a supplied inventory of synthetic Splunk/QRadar detections; ask GitHub Copilot agent mode with the Sentinel MCP server to help translate two detections to KQL, then verify them manually. **[Sample data / guided walkthrough]** The AI-powered SIEM migration experience requires Security Copilot, so it is taught with Microsoft documentation only | Defender portal SIEM migration | Configure detections / platform | — |
| 87 | Cost Management & Optimization at Scale: Pricing Tiers, Cost Estimator, Duplicate Defender XDR Ingestion & SOC Optimization | Control Sentinel spend with tiers, filters and recommendations | Review Usage reports and the cost estimator. **[Sample data / guided walkthrough]** Compare pay-as-you-go and commitment-tier costs using a synthetic monthly volume, and walk through duplicate-ingestion recommendations. Purchase no commitment tier | Cost Management, Defender portal | Configure platform: SOC optimization | — |
| 88 | Detection Engineering Lifecycle & Purple Teaming: Requirements, Validation, ATT&CK Coverage & Continuous Improvement | Run detections as a lifecycle with validation and metrics | Build a detection backlog; validate with Atomic tests; update coverage | VS Code, Git, Analytics | Configure detections | T1059.001 |

## Stage 10: End-to-End Capstone: Detect, Investigate and Respond (Lessons 89–93)

Five-part capstone on a fictional organization using synthetic and pre-recorded lab data plus safe attack simulation.

| # | Lesson (2027) | Objective | Hands-on lab | Tools | SC-200 domain / skill | ATT&CK |
|---:|---|---|---|---|---|---|
| 89 | Capstone Part 1 — Scope the Fictional Organization, Onboard Sources & Validate Data Health | Stand up the capstone SOC environment and confirm telemetry | Deploy lab sources/sample data; write data-health checks | Defender portal, VS Code | Ingest data / platform | — |
| 90 | Capstone Part 2 — Build ATT&CK-Mapped Detections, Watchlists & Tuning | Create the detection layer for the scenario | Build and tune Sentinel detections mapped to ATT&CK; use GitHub Copilot agent mode with the Sentinel MCP server to draft one detection, verify it manually, and commit as code | Analytics, VS Code, Git, GitHub Copilot agent mode, Sentinel MCP | Configure detections | T1566, T1059, T1078 |
| 91 | Capstone Part 3 — Simulated Attack: Triage, Investigate & Hunt the Intrusion | Detect and investigate a multi-stage simulated intrusion | Run a safe Atomic Red Team simulation in the isolated lab; triage alerts; investigate the incident graph; hunt for related activity and cross-check one GitHub Copilot + Sentinel MCP hunt by hand | Incidents, Advanced hunting, VS Code, GitHub Copilot agent mode, Sentinel MCP | Respond / hunting | T1566, T1059.001, T1021, T1078 |
| 92 | Capstone Part 4 — Respond & Automate: Automation Rules, Approval Playbook, Case & Incident Report | Contain and document the incident with automation | Configure automation; run approval playbook; complete case and report | Automation, Logic Apps, cases | Configure automation / respond | T1486 |
| 93 | Capstone Part 5 — Measure & Improve: Metrics Workbook, Coverage Gaps, Cost Review, Runbook & Handover | Measure outcomes and deliver an operational runbook | Build metrics workbook; document coverage, cost and lessons learned; present handover; run the final cleanup checklist (delete lab resources, confirm recurring billing is off, remove the MCP connection) | Workbooks, VS Code | Configure platform / all domains | — |

---

## 6. Lab environment architecture

**Design goal: $0 lab cost** for Emmanuel Corels during recording and for learners. Every lab runs on safe data: Microsoft's pre-recorded Training Lab data, synthetic logs generated by course scripts, or telemetry produced by harmless Atomic Red Team tests on isolated lab VMs that the student owns. No real user, customer or production data is used.

```text
One Microsoft Entra tenant (Microsoft 365 E5 free trial: 25 licenses, 1 month)
   |
   +-- Microsoft Defender portal -> Defender XDR, Defender for Endpoint, Defender for Office 365,
   |                                Defender for Identity, Defender for Cloud Apps, Purview
   |                                (synthetic users and test mailboxes)
   |
   +-- Azure free account subscription ($200 credit, 30 days, spending limit ON)
         Resource group: rg-eca-soc-lab
           +-- One Log Analytics workspace -> Microsoft Sentinel free trial (31 days, 10 GB/day)
           |     +-- Microsoft Sentinel Training Lab data (~10 MB)
           |     +-- Synthetic logs via custom table + DCR / Logs Ingestion API (course scripts in VS Code)
           |     +-- Watchlists, analytics rules, automation rules, workbooks
           |     +-- Data lake tier for a few small tables -> Sentinel MCP data exploration collection
           +-- Small Windows lab VM + AMA + Defender for Endpoint (deallocated between sessions)
           +-- Small Linux forwarder VM + AMA -> Syslog / CEF via AMA
           +-- Logic Apps playbooks (Consumption only) for SOAR lessons
           +-- Budget + cost alerts, daily ingestion cap

Student workstation (browser + VS Code, prompt corels@ecacademy-lab)
   +-- VS Code: GitHub Copilot Free agent mode -> https://sentinel.microsoft.com/mcp/data-exploration
   |                                               (Security Reader minimum; human verification)
   +-- Local isolated lab VM(s) for Atomic Red Team (host-only network, snapshots, no production connectivity)
```

Keep the lab VMs isolated from production and employer networks, with no public inbound RDP or SSH. Reuse the same two small VMs across the AMA, Defender for Endpoint and Atomic Red Team lessons.

**Microsoft Sentinel Training Lab.** The official lab in the Azure/Azure-Sentinel GitHub repo (`Tools/Microsoft-Sentinel-Training-Lab`) deploys a Sentinel workspace and ingests pre-recorded data to simulate scenarios. Its README says to expect very little or no cost because the data is about 10 MB. It requires the workspace to be connected to the Defender portal and set as the primary workspace, and recommends enabling the data lake. Its exercises cover hunting across CrowdStrike, Palo Alto, Okta and AWS data, MDTI threat intelligence, MITRE ATT&CK coverage, automation rules, optional MDE device isolation, port-scan threshold tuning, Okta MFA factor manipulation, watchlists, cost and table management, data lake KQL jobs and notebooks, MCP server demo prompts, ADLS Gen2 federation, split transformation, and custom graphs. The course uses it as the shared dataset and adds its own synthetic scenarios and projects. Custom detection rule deployment from that lab needs a managed identity with a Graph permission; the course skips that setup and creates one custom detection manually in Lesson 35 using the E5 trial.

**Attack simulation.** Atomic Red Team describes itself as "a library of tests mapped to the MITRE ATT&CK framework" that teams use to "quickly, portably, and reproducibly test their environments", run from the command line or with Invoke-Atomic. The course runs only selected, low-risk tests, on isolated lab VMs with snapshots, and cleans up afterwards. Tests that change security settings, touch credentials or reach the network are excluded or run only in clearly isolated conditions.

### 6.1 Zero-cost path & 30-day trial window

**Goal:** neither Emmanuel Corels (recording) nor learners spend their own money. The lab uses free trials and free plans only. A few small services, such as short-lived VMs, data lake queries and Logic Apps runs, draw on the Azure free account's **$200 credit**; the card is not charged while the spending limit stays on.

| Offer | What it provides |
|---|---|
| **Azure free account** | $200 credit for 30 days, with a spending limit turned on by default. The phone number and card are used for identity verification only; a temporary $1 verification hold may appear and is reversed. When the credit runs out, services are disabled. Do not upgrade to pay-as-you-go and do not remove the spending limit. |
| **Microsoft Sentinel free trial** | First 10 GB/day in the Analytics plan is free for 31 days (maximum 20 workspaces per tenant). Data lake and Logic Apps charges are not waived; these small charges are paid from the Azure credit. |
| **Microsoft 365 E5 free trial** | 25 user licenses for 1 month. Used for Defender XDR, Defender for Endpoint, Defender for Office 365, Defender for Identity, Defender for Cloud Apps and Purview. |
| **GitHub Copilot Free** | Free plan with a limited allowance of AI credits; includes agent mode and MCP. |
| **No cloud** | Reading, diagrams, VS Code and synthetic files, before the trials start and after they end. |

**Which lessons need which trial**

Each lesson appears once, under the main access it needs.

| Lessons | Required access |
|---|---|
| 1–4 | No trial. Complete these before starting any trial. |
| 5–7 | Start all three trials (Azure free account, Sentinel free trial, Microsoft 365 E5 free trial) and set up the shared tenant |
| 8–13, 15–34, 36–39, 44, 51–53, 55–60, 62–63, 65–68, 73–75, 78, 80–82, 87–89, 92–93 | Azure free account + Sentinel free trial |
| 35, 40, 42, 45–50, 54, 70, 76–77 | Azure free account + Sentinel free trial + **Microsoft 365 E5 free trial** |
| 14, 41, 43, 61, 64, 69, 72, 79, 83, 86, 90–91 | Azure free account + Sentinel free trial + Sentinel data lake + **GitHub Copilot Free with the Sentinel MCP server** |
| 71, 84, 85 | No extra service. Lesson 71 (Fabric and federation) and Lesson 85 (MSSP/multi-tenant) use sample data and guided walkthroughs. Lesson 84 is the only Security Copilot lesson and uses Microsoft docs and official screenshots. |

**Record and learn within one window**
1. Before Day 1, complete Lessons 1–4, clone the course repo, and download local lab VM images and Atomic Red Team. Prepare scripts and synthetic data in advance so no trial days are spent on preparation.
2. On **Day 1**, start all three trials together in **one Entra tenant**. Microsoft requires Defender XDR and Microsoft Sentinel to be in the same Microsoft Entra tenant. Microsoft also allows an existing Microsoft 365 or Entra tenant to add the E5 trial. Confirm the Azure subscription and the E5 trial are in the same tenant before onboarding Sentinel.
3. Immediately turn off **recurring billing** for Microsoft 365 E5 in the Microsoft 365 admin center (**Billing > Your products**). A trial renews to an annual term subscription by default unless recurring billing is turned off.
4. Recommended schedule:
   - Days 1–4: Lessons 5–15
   - Days 5–9: Lessons 16–28
   - Days 10–13: Lessons 29–41
   - Days 14–17: Lessons 42–55
   - Days 18–19: Lessons 56–61
   - Days 20–23: Lessons 62–73
   - Days 24–25: Lessons 74–80
   - Days 26–27: Lessons 81–88
   - Days 28–29: Capstone, Lessons 89–93
   - Day 30: final cleanup
5. The Azure credit lasts 30 days, which is shorter than the Sentinel trial's 31 days, so **Day 30 is the deadline**. The course does not assume that learners can obtain a second free trial.
6. After the window, learners can still review exported queries, Sigma rules, notebooks, reports and synthetic data locally.

**Cost guardrails**
- **Keep the Azure spending limit on.** Never upgrade the lab subscription to pay-as-you-go. The spending limit does not cover some separately billed Marketplace or third-party services; do not create any.
- **Budget and alerts:** on Day 1, create a $20 monthly budget with email alerts at 25%, 50%, 75% and 100% ($5, $10, $15, $20), plus a forecast alert. Budgets only notify and do not stop resources; cost data can lag 8–24 hours. Stop and investigate if an alert fires.
- **Daily ingestion cap:** set a 1 GB daily cap on the workspace as a safety limit. It applies to Analytics and Basic tables, not Auxiliary tables, and stops collection when reached.
- **One workspace:** use pay-as-you-go Sentinel pricing, which is free during the Sentinel trial. Never buy a commitment tier (these start at 100 GB/day) and do not create a second workspace.
- **Small data:** Training Lab data is about 10 MB, and synthetic data stays in MBs. Check `Usage` at the end of each stage.
- **VMs:** create only small VMs, deallocate them after every session, and delete them together with their disks when no later lesson needs them.
- **Data lake and MCP:** enable the data lake only for the few tables used in labs. Use short time ranges with table discovery and KQL query tools. Run one-time KQL jobs and leave no scheduled ones running. These small lake charges are covered by the Azure credit.
- **No Security Copilot SCUs:** do not provision Security Copilot capacity ($4 per provisioned SCU per hour) and do not enable overage. Disable the MCP entity analyzer tools (`analyze_user_entity`, `analyze_url_entity`), which require the Security Copilot Contributor role and consume SCUs; do entity lookups with ordinary KQL instead. Do not run live Security Copilot labs even if the service appears in the tenant.
- **No Fabric or paid integrations:** Fabric lessons are guided walkthroughs. Use Consumption Logic Apps and run playbooks only a few times.
- **GitHub Copilot:** stay on GitHub Copilot Free, combine prompts to stay within its limited AI credits, and do not enable paid additional usage. Every AI lab also provides the prompt and an equivalent manual KQL query or draft in the course repo.
- **Delete resources:** delete playbooks and disable unneeded automation after Stage 8. By Day 30, export the work to keep, offboard the lab device from Defender for Endpoint, delete `rg-eca-soc-lab` (workspace, playbooks, VMs, disks, data collection rules and identities), check for leftover resources outside that resource group, confirm Microsoft 365 recurring billing is off, and remove the Sentinel MCP server from VS Code.

## 7. Cost-control plan

| Guardrail | Detail (source) |
|---|---|
| Azure free account | $200 credit for 30 days; spending limit on by default and equal to the credit; card used for identity verification; no charge unless the user moves to pay-as-you-go (Azure free account and spending limit pages). |
| Sentinel free trial | First 10 GB/day ingested with the Analytics logs plan is free for 31 days, limited to 20 workspaces per tenant. Logic Apps automation and data lake charges still apply during the trial and are paid from the Azure credit (Sentinel billing page). The Training Lab README says "30-day free trial"; the course plans around 30 days. |
| Microsoft 365 E5 free trial | 25 user licenses for one month; assign licenses to test users; turn off recurring billing to prevent automatic renewal to a paid annual subscription. |
| Small dataset | Training Lab data is about 10 MB; synthetic data is kept to MBs. |
| Budgets and cap | $20 budget with alerts at 25/50/75/100%; budgets alert but do not stop resources. 1 GB daily ingestion cap for Analytics/Basic tables. Query the `Usage` table (Training Lab exercise 9). |
| Tiers | Keep primary security data in the analytics tier; put a small verbose sample in lower-cost tiers or the data lake tier; use summary rules to keep aggregates in Analytics tables. Data lake queries, notebooks and lake-only ingestion have their own meters, so lake use is limited to small queries; hosted notebook and custom-graph compute are guided walkthroughs. |
| Playbooks | The Logic Apps Consumption plan includes an initial number of free built-in operations; above that, executions are metered and paid from the Azure credit. Keep runs few and delete playbooks after Stage 8. |
| MCP and Security Copilot | The MCP server itself has no extra cost; its tools use underlying meters such as data lake queries. Entity analyzer has consumed SCUs since April 1, 2026 and is disabled in all labs. No Security Copilot SCUs are provisioned. |
| GitHub Copilot | GitHub Copilot Free with a limited allowance. Manual equivalents are supplied for every AI lab. |
| Features outside the free trials | Fabric and data federation, paid Defender for Cloud plans, the AI-powered SIEM migration tool (requires Security Copilot), multi-tenant MSSP setups and live Security Copilot are taught with sample data or guided walkthroughs, and are marked in the lesson table. |
| Teardown | Deallocate VMs after each session; delete playbooks after Stage 8; final teardown checklist in Lesson 93. |

## 8. Ethics and legal guardrails

- Only test systems, tenants and subscriptions the student owns or is explicitly authorized in writing to test. Atomic Red Team and any simulation run only inside the isolated lab.
- Never run attack simulation against employer, client, cloud-provider shared or third-party systems; follow each tool's license and the cloud provider's acceptable-use terms.
- Use synthetic or pre-recorded sample data only. Treat real security logs as sensitive personal data; do not upload them to the lab.
- Response actions (disabling accounts, isolating devices, blocking indicators) are taught with approval gates and lab-only targets.
- AI assistance (GitHub Copilot agent mode with the Sentinel MCP server) is used for natural-language KQL, triage, entity lookup, hunting, and drafting detections and playbooks. Its output is always verified against raw evidence before action. Connect with at least the Security Reader role; review and deploy drafted detections and playbooks manually. Only synthetic lab data is sent to the AI assistant, and instructions found inside log content are treated as untrusted data.
- Responsible disclosure and chain-of-custody basics are covered in Lesson 4 and the capstone report.

## 9. What changed in 2025–2026 that this course covers

| When | Change | Where covered |
|---|---|---|
| May 2025 | All Microsoft Sentinel use cases generally available in the Defender portal; unified IdentityInfo table | Lessons 6, 59 |
| June 2025 | Codeless Connector Platform (CCP) renamed Codeless Connector Framework (CCF); summary rule templates preview | Lessons 23, 26 |
| July 2025 | Sentinel data lake introduced; table management and retention in the Defender portal; new customers auto-onboarded to the Defender portal; no limit on workspaces onboarded | Lessons 6, 25 |
| Sept 2025 | Sentinel "evolving into a SIEM and platform": data lake GA, Sentinel graph (preview), Sentinel MCP server (preview); new UEBA data sources | Lessons 59, 68–71 |
| Oct–Nov 2025 | STIX export (preview); UEBA experiences in the Defender portal; standardized account entity naming announced | Lessons 58, 59, 78 |
| Jan 2026 | Azure-portal retirement date updated to **March 31, 2027**; UEBA behaviors layer preview | Lessons 6, 60 |
| Feb 2026 | UEBA behaviors layer GA, with behaviors workbook | Lesson 60 |
| Mar 2026 | Sentinel repositories (content as code) GA | Lesson 40 |
| Apr 2026 | AI-powered SIEM migration tool GA (Splunk, QRadar); cost estimation tool (preview); row-level scoping (preview); custom graphs (preview); VS Code connector builder agent (preview); filter and split (preview); entity analyzer GA; account-name automation change effective July 1, 2026 | Lessons 7, 23, 27, 71, 78, 85–87 |
| May 2026 | AI playbook generation GA; UEBA settings consolidated | Lessons 59, 79 |
| June–July 2026 | Link behavior results to incidents (preview); graph tools in MCP (preview); custom detection rules as code in repositories (preview) | Lessons 40, 60, 69 |
| Aug 2026 | UEBA behaviors/anomalies for more sources (Fortinet, Check Point, Zscaler, AWS GuardDuty) (preview) | Lesson 59–60 |
| Sept 2026 | Integrated SIEM and data lake onboarding; lake tier enabled via Table management; interactive KQL on lake data in advanced hunting; Fabric mirroring/federation; MCP triage collection | Lessons 25, 68, 71 |
| Oct 2026 | MITRE ATT&CK v20 released (Oct 13, 2026; current v20.2), adding e.g. the ARTEX agentic framework | Lesson 3 |
| Dec 2026 | Stop duplicate Defender XDR table ingestion per table; new workspaces auto-connect to the Defender portal | Lessons 6, 87 |
| SC-200 | Skills outline "as of January 19, 2027" adds/keeps case management, agentic AI with embedded Security Copilot, hunting graphs incl. blast radius, Sentinel graph, data lake KQL jobs, summary rule tables, notebooks incl. Sentinel MCP Server | Mapped per lesson |

**Top 5 most notable:**
1. Sentinel moves fully to the Microsoft Defender portal: after **March 31, 2027** it is no longer supported in the Azure portal (date updated January 2026 from the earlier July 2026).
2. Microsoft Sentinel data lake (GA September 2025) with analytics vs data lake tiers, up to 12 years retention, KQL jobs and notebooks; from September 23, 2026 onboarding is integrated and lake data is queried in advanced hunting, with Fabric mirroring.
3. UEBA behaviors layer (GA February 2026) and expanded UEBA anomalies, surfaced in investigations and incidents.
4. AI in the SOC: Security Copilot incident summaries/guided response, autonomous Copilot agents, the Sentinel MCP server (preview, September 2025), and AI playbook generation (GA May 2026).
5. Engineering and migration changes: content as code repositories GA (March 2026), AI-powered SIEM migration tool GA (April 2026), and the July 1, 2026 account-entity naming change affecting automation.

Also notable: custom detections are described by Microsoft as "now the best way to create new rules across Microsoft Sentinel SIEM Microsoft Defender XDR"; livestreams are no longer available (use KQL jobs, analytics rules or playbooks); the Log Analytics agent retired August 31, 2024, so collection uses AMA.

## 10. SC-200 coverage map (outline "as of January 19, 2027"; page last updated 2026-12-22)

| SC-200 domain (weight) | Skill area | Lessons |
|---|---|---|
| Manage a security operations environment (40–45%) | Configure automation for Defender XDR and Sentinel (automation rules, playbooks, attack disruption, notifications/tuning) | 38, 54, 74–80 |
| | Configure the Sentinel SIEM and platform (roles, retention across Analytics/Data lake/XDR tiers, workbooks, SOC optimization) | 5–7, 25, 28, 81–82, 87 |
| | Ingest data (connectors, Windows Security Events via AMA + DCR, WEF, Syslog/CEF via AMA, Azure activity, threat indicators, custom tables) | 16–24, 57 |
| | Configure detections (custom detections, analytics rules incl. scheduled/NRT/TI/ML, MITRE coverage, anomalies) | 29–41, 59 |
| Respond to security incidents (35–40%) | Respond to alerts and incidents in Defender XDR (Office 365, Purview, Defender for Cloud, Cloud Apps, Entra ID, Defender for Identity, Sentinel, agentic AI/Security Copilot, complex attacks, case management) | 42–55, 83–84 |
| | Respond in Defender for Endpoint (timelines, live response, evidence, disruption) | 47, 54 |
| | Investigate Microsoft 365 activities (Purview Audit, Content search, Graph activity logs) | 50 |
| Perform threat hunting (20–25%) | Defender XDR hunting (tables, KQL, advanced hunting, TI interpretation, hunting graphs/blast radius, Sentinel graph) | 8–15, 56–58, 70 |
| | Sentinel platform hunting (hunting queries, data lake KQL jobs, summary rule tables, notebooks incl. Sentinel MCP Server) | 14, 26, 62–69, 71–73, 83 |

SC-200 note on AI: the exam objective "Investigate incidents by using agentic AI, including embedded Microsoft Security Copilot" is covered conceptually in Lesson 84. The equivalent hands-on workflow is practiced with GitHub Copilot and the Sentinel MCP server in Lessons 14, 43, 61, 64, 69 and 83.

Scope note: SC-200 also tests Defender XDR-specific configuration (MDE advanced features, ASR rules, device groups). The course introduces these where they affect SOC analysts, but it is a Sentinel-centered course, not a full Defender XDR administration course.

## 11. Sources (all accessed 2026-12-31)

**Microsoft Learn — Sentinel and Defender**
- Microsoft Sentinel in the Microsoft Defender portal (March 31, 2027 Azure-portal end; feature comparison; navigation): https://learn.microsoft.com/en-us/azure/sentinel/microsoft-sentinel-defender-portal
- What is Microsoft Sentinel?: https://learn.microsoft.com/en-us/azure/sentinel/overview
- What's new in Microsoft Sentinel (2025–2026 changes): https://learn.microsoft.com/en-us/azure/sentinel/whats-new
- What is Microsoft Sentinel data lake?: https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-lake-overview
- Plan costs and understand Microsoft Sentinel pricing and billing (free trial 10 GB/day, 31 days): https://learn.microsoft.com/en-us/azure/sentinel/billing
- Log retention tiers in Microsoft Sentinel: https://learn.microsoft.com/en-us/azure/sentinel/log-plans
- Configure a table plan in a Log Analytics workspace (Analytics, Basic, Auxiliary/Lake): https://learn.microsoft.com/en-us/azure/azure-monitor/logs/logs-table-plans
- Aggregate Microsoft Sentinel data with summary rules: https://learn.microsoft.com/en-us/azure/sentinel/summary-rules
- Threat detection in Microsoft Sentinel (rule types; custom detections note): https://learn.microsoft.com/en-us/azure/sentinel/detect-threats-built-in
- Near-real-time (NRT) rules: https://learn.microsoft.com/en-us/azure/sentinel/near-real-time-rules
- Create custom detection rules in Microsoft Defender XDR: https://learn.microsoft.com/en-us/defender-xdr/custom-detection-rules
- Ingest syslog and CEF messages with the Azure Monitor Agent: https://learn.microsoft.com/en-us/azure/sentinel/connect-cef-syslog-ama
- [Deprecated] Syslog with the Log Analytics agent (AMA migration; agent retired Aug 31, 2024): https://learn.microsoft.com/en-us/azure/sentinel/connect-syslog
- Microsoft Sentinel data connectors reference: https://learn.microsoft.com/en-us/azure/sentinel/data-connectors-reference
- Create a pull codeless connector (CCF): https://learn.microsoft.com/en-us/azure/sentinel/create-codeless-connector
- Normalize data with ASIM: https://learn.microsoft.com/en-us/azure/sentinel/normalization
- UEBA in Microsoft Sentinel: https://learn.microsoft.com/en-us/azure/sentinel/identify-threats-with-entity-behavior-analytics
- Threat intelligence in Microsoft Sentinel: https://learn.microsoft.com/en-us/azure/sentinel/understand-threat-intelligence
- Watchlists: https://learn.microsoft.com/en-us/azure/sentinel/watchlists
- Workbooks: https://learn.microsoft.com/en-us/azure/sentinel/monitor-your-data
- Investigate incidents (legacy page; notes newer experience): https://learn.microsoft.com/en-us/azure/sentinel/investigate-cases
- Threat hunting in Microsoft Sentinel (hunts preview; livestreams retired): https://learn.microsoft.com/en-us/azure/sentinel/hunting
- MITRE ATT&CK coverage in Microsoft Sentinel: https://learn.microsoft.com/en-us/azure/sentinel/mitre-coverage
- Jupyter notebooks: https://learn.microsoft.com/en-us/azure/sentinel/notebooks
- Automation rules: https://learn.microsoft.com/en-us/azure/sentinel/automate-incident-handling-with-automation-rules
- Playbooks (Logic Apps): https://learn.microsoft.com/en-us/azure/sentinel/automate-responses-with-playbooks
- Security Copilot with Microsoft Sentinel: https://learn.microsoft.com/en-us/azure/sentinel/sentinel-security-copilot
- Microsoft Sentinel support for MCP: https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-mcp-overview
- Microsoft Sentinel graph: https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-graph-overview
- Roles and permissions: https://learn.microsoft.com/en-us/azure/sentinel/roles
- Content hub / out-of-the-box content: https://learn.microsoft.com/en-us/azure/sentinel/sentinel-solutions
- Deploy content as code from your repository: https://learn.microsoft.com/en-us/azure/sentinel/ci-cd
- SOC optimization access: https://learn.microsoft.com/en-us/azure/sentinel/soc-optimization/soc-optimization-access
- Plan your migration to Microsoft Sentinel: https://learn.microsoft.com/en-us/azure/sentinel/migration
- SIEM migration experience: https://learn.microsoft.com/en-us/azure/sentinel/siem-migration
- Multiple workspace view: https://learn.microsoft.com/en-us/azure/sentinel/multiple-workspace-view
- KQL quick reference: https://learn.microsoft.com/en-us/kusto/query/kql-quick-reference
- SC-200 study guide: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/sc-200

**Microsoft / GitHub labs and pricing**
- Microsoft Sentinel Training Lab: https://github.com/Azure/Azure-Sentinel/tree/master/Tools/Microsoft-Sentinel-Training-Lab
- Azure free account: https://azure.microsoft.com/en-us/pricing/purchase-options/azure-account
- Atomic Red Team: https://github.com/redcanaryco/atomic-red-team

**Zero-cost lab plan and GitHub Copilot with Sentinel MCP (added in v2)**
- Set up your Microsoft Defender XDR trial in a lab environment (Microsoft 365 E5 trial: 25 user licenses for a month): https://learn.microsoft.com/en-us/defender-xdr/setup-m365deval
- Try or buy a Microsoft 365 subscription (turn off recurring billing): https://learn.microsoft.com/en-us/microsoft-365/commerce/try-or-buy-microsoft-365
- Microsoft Defender XDR prerequisites (Microsoft 365 E5): https://learn.microsoft.com/en-us/defender-xdr/prerequisites
- Connect Microsoft Sentinel to the Microsoft Defender portal (same tenant): https://learn.microsoft.com/en-us/azure/sentinel/microsoft-sentinel-onboard
- Azure spending limit: https://learn.microsoft.com/en-us/azure/cost-management-billing/manage/spending-limit
- Create budgets and alerts: https://learn.microsoft.com/en-us/azure/cost-management-billing/costs/tutorial-acm-create-budgets
- Set a daily cap on a Log Analytics workspace: https://learn.microsoft.com/en-us/azure/azure-monitor/logs/daily-cap
- Azure Logic Apps consumption and Standard pricing models: https://learn.microsoft.com/en-us/azure/logic-apps/logic-apps-pricing
- Use an MCP tool in Visual Studio Code: https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-mcp-use-tool-visual-studio-code
- Get started with Microsoft Sentinel MCP server: https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-mcp-get-started
- Data exploration tool collection (endpoint https://sentinel.microsoft.com/mcp/data-exploration; Security Reader; entity analyzer SCU requirement): https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-mcp-data-exploration-tool
- GitHub Copilot plans (Copilot Free includes agent mode and MCP): https://docs.github.com/en/copilot/get-started/plans
- GitHub blog: agent mode and MCP support for VS Code users: https://github.blog/news-insights/product-news/github-copilot-agent-mode-activated/
- Security Copilot inclusion for Microsoft 365 E5 and E7: https://learn.microsoft.com/en-us/copilot/security/security-copilot-inclusion
- Microsoft Security Copilot pricing ($4 per provisioned SCU per hour): https://azure.microsoft.com/en-us/pricing/details/microsoft-security-copilot/

**Industry frameworks**
- MITRE ATT&CK updates (v20, Oct 13, 2026; v20.2): https://attack.mitre.org/resources/updates/ and https://attack.mitre.org/resources/versions/
- MITRE D3FEND (matrix version 1.7.0 shown): https://d3fend.mitre.org/
- NIST SP 800-61 Rev. 3 (April 2025): https://csrc.nist.gov/pubs/sp/800/61/r3/final and https://csrc.nist.gov/projects/incident-response
- NIST CSF 2.0: https://www.nist.gov/cyberframework
- Lockheed Martin Cyber Kill Chain: https://www.lockheedmartin.com/en-us/capabilities/cyber/cyber-kill-chain.html
- Pyramid of Pain (David Bianco, 2013): https://detect-respond.blogspot.com/2013/03/the-pyramid-of-pain.html
- SOC-CMM: https://www.soc-cmm.com/
- Sigma rule repository: https://github.com/SigmaHQ/sigma
- PEAK Threat Hunting Framework (Splunk SURGe): https://www.splunk.com/en_us/blog/security/peak-threat-hunting-framework.html
- TaHiTI Threat Hunting Methodology v2.0 (FI-ISAC NL, 2026): https://www.nvb.nl/media/vw3iwzhb/tahiti-threat-hunting-methodology_v20.pdf

**Jobs and metrics**
- KORE1, SOC Analyst Job Description Template 2026 (tier duties, SIEM/ATT&CK/scripting requirements): https://www.kore1.com/soc-analyst-job-description-template/
- Prophet Security, SOC Metrics & KPIs That Matter in 2026 (MTTD, MTTR): https://www.prophetsecurity.ai/blog/soc-metrics-that-matter-mttr-mtti-false-negatives-and-more

**Academy format references**
- /workspace/eca-bot-hub/shared/ACADEMY_STANDARDS.md (incl. VS Code rule, 2026-12-31), /workspace/ai-agents-2027/repo/CURRICULUM_2027.md, /workspace/data-analysis-2027/CURRICULUM.md

## 12. Uncertainties and items to verify at build time

1. **Trial eligibility and one tenant.** The Azure free account offers are aimed at new customers. Learners who already used the Azure free account or a Microsoft 365 trial may not get the same offers; they can use the local and synthetic fallbacks. Before recording, confirm that the chosen signup path puts the Azure free account and the E5 trial in the same Entra tenant.
2. **E5 trial feature readiness.** A brand-new E5 tenant has little security telemetry. Defender for Identity uses on-premises Active Directory signals, which the basic lab does not build, so those investigations use synthetic data. Confirm during setup which Purview, Defender for Cloud Apps and graph views the trial tenant provides.
3. **Included Security Copilot capacity counts paid licenses.** Microsoft describes the included capacity as 400 SCU per month per 1,000 *paid* user licenses. The course does not rely on the E5 trial providing Security Copilot.
4. **Data lake region and MCP.** Most Sentinel MCP tools require data lake onboarding, and the data exploration page is marked as prerelease. Check data lake availability in the chosen region before recording.
5. **GitHub Copilot Free limits.** The free plan has a limited allowance of AI credits. Before recording, confirm how much of that allowance the AI labs consume; manual equivalents are included.
6. **Finishing the course in 30 days.** The single-window schedule needs about 3–4 lessons a day. The Course Introduction is assembled from clips captured during the same window.
7. **Preview features.** Several items are preview: Sentinel graph, custom graphs, MCP server, hunts, row-level scoping, filter and split, data federation, linking behaviors to incidents, STIX export, and the MITRE page. Lessons label preview status and avoid depending on preview-only behavior.
8. **Free trial wording.** The billing page says 31 days / 10 GB per day; the Training Lab README says 30 days. Data lake and Logic Apps charges still apply during the trial; both are planned to use the Azure credit.
9. **Portal churn before March 31, 2027.** Navigation and onboarding changed several times in 2025–2026 (for example September 2026 data lake onboarding and December 2026 auto-connection). Screens must be re-checked against the live Defender portal when each lesson is recorded.
10. **Job-market evidence is limited.** The tier duties come from one staffing-firm template (KORE1); a Tier 1 posting page (MNP) returned HTTP 403 and was not used. Metrics definitions come from a vendor blog. Both are indicative, not authoritative.
11. **Pages not retrieved.** Dedicated pages for the UEBA behaviors layer and case management returned 404 at guessed URLs; those features are sourced from the What's new page, the Defender-portal comparison and the SC-200 outline instead. SOC-CMM content was only confirmed at site level (maturity assessment tool).
12. **ATT&CK technique names** in the table use stable IDs; names and any v20 restructuring should be checked against ATT&CK v20.2 during lesson builds.
13. **Lesson count** (93) is a proposal; section 2 lists trims if a shorter course is preferred.
