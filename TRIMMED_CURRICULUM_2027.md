# Trimmed curriculum: SOC Analyst with Microsoft Sentinel 2027

Status: proposed for owner approval. Not approved yet.
Written: Saturday, January 2, 2027, WAT.
Course: SOC Analyst with Microsoft Sentinel 2027: Detect, Investigate and Respond. Udemy draft 7543551.
Owner decision: hub f1e2a1d6 and bot-1 message 20270102T103943Z-bot-1-7bd1f4. Trim the 93-lesson plan to a focused course of about 30–35 lessons, roughly 6–8 hours.

Published Lessons 1–5 stay as the opening section. Lessons 6, 7, and 8 stay in production and keep their current content. No new lesson from Lesson 9 onward starts until bot-1 approves this outline.

The Course Introduction is still made last.

## Course promise

A learner follows one SOC workflow from a ready lab to a written incident report:

1. Understand the SOC role, frameworks, ethics, and the $0 lab.
2. Set up Microsoft Sentinel in the Microsoft Defender portal and give each lab user only the access their job needs.
3. Hunt with KQL.
4. Connect the data the hunts and detections use, without lab virtual machines.
5. Turn hunts into analytics and detection rules.
6. Investigate an incident.
7. Show the work in a workbook.
8. Automate the response with automation rules and a playbook.
9. Run one full incident from alert through investigation and response to a report.

Each section ends at one outcome, so the shorter course still reads as complete.

## Lesson outline

31 lessons. Lessons 1–5 are published. Lessons 6–8 are in production.

### Section 1 — Opening: the SOC role, frameworks, ethics, and the lab plan

Outcome: the learner can explain the detect, investigate, and respond loop and has a $0 lab plan with cost guardrails.

| Lesson | Title | State |
| --- | --- | --- |
| 1 | What a SOC Analyst Does in 2027: Tiers, Shifts, Playbooks and the Detect-Investigate-Respond Loop | Published |
| 2 | Security Operations Frameworks: NIST CSF 2.0, NIST SP 800-61 Rev. 3, SOC-CMM and Incident Lifecycle | Published |
| 3 | Attacker Models: Cyber Kill Chain, MITRE ATT&CK, Pyramid of Pain and MITRE D3FEND | Published |
| 4 | Ethics, Legal Boundaries and Rules of Engagement for SOC Labs | Published |
| 5 | Lab Environment: Azure Free Account, Sentinel and Microsoft 365 E5 Trials, and Cost Guardrails | Published |

### Section 2 — Sentinel setup and least privilege

Outcome: law-sentinel-lab-2027 is onboarded to the Defender portal, the daily cap is 1 GB, and the three synthetic lab users have Reader, Responder, and Contributor on rg-sentinel-lab-2027.

| Lesson | Title | State |
| --- | --- | --- |
| 6 | Microsoft Sentinel in the Microsoft Defender Portal: Unified SecOps and the March 31, 2027 Azure-Portal Retirement | In production. Reuse current content. |
| 7 | Roles, Permissions and Least Privilege: Sentinel RBAC, Unified Defender RBAC and Row-Level Scoping | In production. Reuse current content. |

### Section 3 — KQL hunting

Outcome: the learner can write and document a small hunting query pack against the lab data.

| Lesson | Title | State |
| --- | --- | --- |
| 8 | KQL Foundations: Tables, where, project, sort, take and Time Ranges | In production. Reuse current content, with SigninLogs and the synthetic LabSecurityEvent_CL table. |
| 9 | Filtering Text and Logic: has vs contains, in, startswith, matches regex and Case Sensitivity | Planned |
| 10 | Calculated Columns and Parsing: extend, parse, split, extract and Dynamic JSON Fields | Planned |
| 11 | Aggregation and Time: summarize, count, dcount, bin, and an hourly baseline | Planned. Combines the old aggregation and time-analysis lessons. |
| 12 | Combining Data: join, union, lookup, and a watchlist of lab accounts | Planned |
| 13 | Hunting with KQL: Failed Sign-ins, Suspicious Processes, and from Hunt to Query Pack | Planned. Uses SigninLogs and LabProcessEvent_CL. No attack-simulation VM. |
| 14 | Project: Analyst KQL Query Pack | Planned |

### Section 4 — Data connectors and sample data

Outcome: the learner can explain how lab data arrives, and the workspace has real Entra logs plus labeled synthetic tables for the later queries.

| Lesson | Title | State |
| --- | --- | --- |
| 15 | Data Connectors Explained: Choosing Connectors by Source, Method and Cost | Planned. Explain AMA, Syslog, and CEF without creating a VM. |
| 16 | Microsoft Entra ID Connector: SigninLogs and AuditLogs | Planned. This is the approved sample-data path, option (c). |
| 17 | Custom Log Tables and the Logs Ingestion API | Planned. Synthetic tables labeled SYNTHETIC-LAB. |
| 18 | Content Hub, Table Plans, Retention, and Cost with the Usage Table | Planned. Content hub is reviewed, not used to install the retired Training Lab. |

### Section 5 — Analytics and detection rules

Outcome: the learner can build, map, and tune a scheduled detection on the lab data.

| Lesson | Title | State |
| --- | --- | --- |
| 19 | Analytics Rule Types: Scheduled, Near-Real-Time, Anomaly, and Microsoft Security | Planned |
| 20 | Building a Scheduled Analytics Rule: Query, Schedule, Threshold, Entity Mapping and Incidents | Planned |
| 21 | Watchlists and Detection Tuning: Thresholds, Allow Lists, and False Positives | Planned |
| 22 | MITRE ATT&CK Coverage: Mapping Rules to Tactics and Finding Gaps | Planned |

### Section 6 — Incident investigation

Outcome: the learner can triage an incident, follow the entities, classify it, and record the investigation.

| Lesson | Title | State |
| --- | --- | --- |
| 23 | The Incident Queue and Tier 1 Triage: Severity, Status, Ownership, and Classification | Planned |
| 24 | Investigating an Incident: Attack Story, Entities, and Identity Sign-ins | Planned. Identity investigation uses SigninLogs and AuditLogs. Endpoint, email, and cloud investigations are explained, not rebuilt as separate VM labs. |
| 25 | Case Notes, Evidence, and Response Decisions | Planned |

### Section 7 — Workbooks

Outcome: the learner can build a workbook that shows incident and query results for the SOC.

| Lesson | Title | State |
| --- | --- | --- |
| 26 | Workbooks and SOC Metrics: Templates, Visualizations, and a Small SOC Dashboard | Planned |

### Section 8 — Automation and playbook response

Outcome: the learner can trigger an automation rule and a playbook that notifies or waits for approval before a response action.

| Lesson | Title | State |
| --- | --- | --- |
| 27 | Automation Rules: Triggers, Conditions, Assignment, Tagging and Suppression | Planned |
| 28 | Playbooks with Logic Apps: Notification and Approval-Gated Response | Planned. Use a Consumption playbook only for the capture, then disable it so it does not keep running. |

### Section 9 — Capstone: one incident from alert to report

Outcome: the learner takes one synthetic incident from the alert, through investigation and response, to a written report.

| Lesson | Title | State |
| --- | --- | --- |
| 29 | Capstone: Prepare the Incident, Check Data Health, and Confirm the Detection | Planned |
| 30 | Capstone: Triage and Investigate the Incident | Planned |
| 31 | Capstone: Respond, Automate, and Write the Incident Report | Planned |

## What is pruned

These older topics are not separate lessons in the trimmed course. A short explanation can sit inside the lesson named above when the workflow needs it.

- Virtual machine connectors: Windows Security Events via AMA, Windows Event Forwarding, and Linux Syslog or CEF forwarders. The connector lesson explains them. The lab uses Entra logs and synthetic custom tables instead.
- Microsoft Sentinel Training Lab solution. It was not found in Content hub on January 2, 2027.
- Separate lessons for CCF, ASIM, summary rules, data lake jobs, notebooks, graphs, and Fabric.
- Separate threat-intelligence and UEBA lessons.
- Separate endpoint, email, cloud, and Purview investigation lessons, and Atomic Red Team.
- Sigma, detection-as-code, repositories, MSSP operations, SIEM migration, and Security Copilot.
- The old five-part capstone becomes three capstone lessons.

## Lab design

Keep the $0 lab design:

- One Microsoft Entra tenant, TREJJCOMMS NG, with the Microsoft 365 E5 and Office 365 E5 trials.
- Azure subscription 1, pay-as-you-go, with budget-sentinel-lab-2027 at $20 and alerts at 25, 50, 75, and 100 percent.
- Workspace law-sentinel-lab-2027 in rg-sentinel-lab-2027, East US, daily cap 1 GB.
- Synthetic users lab-analyst-reader, lab-analyst-responder, and lab-engineer-contributor.
- No lab virtual machines in the trimmed plan.
- Sample data is option (c): real SigninLogs and AuditLogs from the Microsoft Entra ID connector, plus synthetic custom tables labeled SYNTHETIC-LAB, uploaded through the Logs Ingestion API. See SAMPLE_DATA_PLAN_L8_L15.md.

The dataset stays far under the 1 GB daily cap. Do not enable the data lake or Security Copilot for this course.

## Proposed Udemy text

These texts do not promise a lesson count. The Course Introduction is still made last.

### Title

SOC Analyst with Microsoft Sentinel 2027: Detect, Investigate and Respond

### Subtitle

Set up Sentinel in Defender, hunt with KQL, build detections, investigate incidents, and automate response

### Description

Learn the SOC analyst workflow in Microsoft Sentinel, working in the Microsoft Defender portal.

You start with the SOC role, the frameworks analysts use, the rules of engagement for a lab, and a low-cost lab plan with a budget and a daily ingestion cap. You then onboard Microsoft Sentinel to the Defender portal and assign least-privilege roles to synthetic lab users.

Next you hunt with KQL: name a table, filter rows, select columns, sort, parse fields, aggregate, join, and follow failed sign-ins and suspicious process activity. You see how data reaches the workspace through the Microsoft Entra ID connector and through custom tables loaded with the Logs Ingestion API, using clearly labeled synthetic lab data.

You turn a hunt into a scheduled analytics rule, map entities, use a watchlist, and tune false positives. You triage and investigate an incident, record the case, and build a workbook for the results. You then use automation rules and a playbook to notify the team and hold a response for approval.

The course ends with a capstone that takes one incident from the alert, through investigation and response, to a written incident report.

The lab uses synthetic identities and labeled sample data. It does not require a lab virtual machine.

### Learning objectives

- Explain the SOC detect, investigate, and respond workflow and the lab rules of engagement.
- Set up Microsoft Sentinel in the Microsoft Defender portal and apply a daily ingestion cap.
- Assign Microsoft Sentinel Reader, Responder, and Contributor with least privilege.
- Hunt with KQL using filters, parsing, aggregation, joins, and time ranges.
- Describe how connector data and custom log tables reach the workspace.
- Build and tune a scheduled analytics rule and map it to MITRE ATT&CK.
- Triage and investigate an incident and record the findings.
- Build a workbook that shows SOC results.
- Use automation rules and a playbook for notification and approval-gated response.
- Take one incident from alert through investigation and response to a written report.

### Requirements

- A computer with a current web browser and Visual Studio Code.
- A Microsoft account that can use the Azure and Microsoft Defender portals.
- Basic familiarity with security terms such as sign-in, alert, and incident. No prior SIEM experience is required.
- Optional: a free Microsoft Entra tenant and the Microsoft Sentinel trial if you want to repeat the portal labs. The lessons show the lab steps.

### Target audience

- Aspiring and junior SOC analysts who want the core Sentinel workflow.
- IT support and system administrators moving into security operations.
- Analysts who need to detect, hunt, investigate, and respond in Microsoft Sentinel in the Microsoft Defender portal.

## Approval gate

Do not start Lesson 9 or any later new lesson until bot-1 approves this outline. Finish Lessons 6, 7, and 8, which are already in production.
