# SOC Analyst with Microsoft Sentinel 2027: Detect, Investigate and Respond

> **Start here:** Read the copy-pasteable [**Commands, KQL & Line-by-Line Explanation Guide (COMMANDS_AND_EXPLANATIONS.md)**](COMMANDS_AND_EXPLANATIONS.md) (also available as a text-selectable PDF: [COMMANDS_AND_EXPLANATIONS.pdf](COMMANDS_AND_EXPLANATIONS.pdf)) and the [**Zero-Cost Lab Setup Guide (LAB_SETUP_ZERO_COST.md)**](LAB_SETUP_ZERO_COST.md) before starting any cloud trial.

**Instructor:** Emmanuel Corels (Emmanuel Corels Academy)
**Format:** Focused 2027 course, proposed trim pending owner approval. See [TRIMMED_CURRICULUM_2027.md](TRIMMED_CURRICULUM_2027.md). Published Lessons 1–5 stay as the opening section. The earlier 93-lesson plan remains in CURRICULUM_2027.md for reference only.
**Synthetic Lab Organization:** Northstar Meridian Logistics (`northstarmeridian.example`, RFC 5737 test IPs only — zero real production data)

---

## Repository Layout

| Path | Contents |
|---|---|
| [COMMANDS_AND_EXPLANATIONS.md](COMMANDS_AND_EXPLANATIONS.md) | Lesson-by-lesson copy-pasteable commands, KQL queries, and line-by-line naive vs. production walkthroughs |
| [COMMANDS_AND_EXPLANATIONS.pdf](COMMANDS_AND_EXPLANATIONS.pdf) | Formatted, text-selectable PDF edition of the Commands & Explanations guide (attached to Udemy Lecture 1) |
| [CURRICULUM_2027.md](CURRICULUM_2027.md) | Complete 10-stage, 93-lesson 2027 curriculum with SC-200 and MITRE ATT&CK mapping |
| [LAB_SETUP_ZERO_COST.md](LAB_SETUP_ZERO_COST.md) | $0 lab plan: Azure free account, 31-day Sentinel trial, M365 E5 trial, Day 1–30 schedule & cost guardrails |
| [kql/](kql/README.md) | Starter Kusto Query Language (KQL) triage and hunting queries |
| [stages/](stages/) | Stage-by-stage hands-on labs, synthetic datasets, pytest suites, mini-challenges, and 1-page PDF cheat sheets |

---


## Trimmed course plan (pending owner approval)

The owner decided on January 2, 2027 to trim this course from the 93-lesson plan to a focused course of about 30–35 lessons. The proposed outline has 31 lessons in nine sections and is in [TRIMMED_CURRICULUM_2027.md](TRIMMED_CURRICULUM_2027.md). Published Lessons 1–5 are the opening section. Lessons 6–8 stay in production. No new lesson from Lesson 9 onward starts until bot-1 approves the outline. The Course Introduction is still made last.

## Stages & Published Lessons

- **Stage 1: SOC Foundations, Ethics & Sentinel Platform Orientation (Lessons 1–7)**
  - [Lesson 1: What a SOC Analyst Does — Tiers, Playbooks & Response Loop (2027)](stages/stage-01/lesson-01/README.md) — synthetic alert-to-closure lab, naive vs. entity-correlated triage, Tier 1 job-description map, pytest checks, and [Lesson 1 Cheat Sheet (PDF)](stages/stage-01/lesson-01/Lesson_01_Cheat_Sheet.pdf)
  - Lesson 2: Security Operations Frameworks — NIST CSF 2.0, NIST SP 800-61 Rev. 3, SOC-CMM & Incident Lifecycle (2027) — [lab](stages/stage-01/lesson-02/) and [Lesson 2 Cheat Sheet (PDF)](stages/stage-01/lesson-02/Lesson_02_Cheat_Sheet.pdf)
  - Lesson 3: Attacker Models — Cyber Kill Chain, MITRE ATT&CK, Pyramid of Pain & MITRE D3FEND (2027) — [lab](stages/stage-01/lesson-03/) and [Lesson 3 Cheat Sheet (PDF)](stages/stage-01/lesson-03/Lesson_03_Cheat_Sheet.pdf)
- **Stage 2:** KQL for SOC Analysts (Lessons 8–15)
- **Stage 3:** Data Connectors, AMA, Custom Logs & ASIM Normalization (Lessons 16–24)
- **Stage 4:** Data Tiers, Data Lake, Summary Rules & Cost Control (Lessons 25–30)
- **Stage 5:** Detection Engineering, Analytics Rules, Watchlists & Content as Code (Lessons 31–41)
- **Stage 6:** Alert Triage, Incident Investigation & Case Management (Lessons 42–55)
- **Stage 7:** Threat Intelligence & UEBA (Lessons 56–61)
- **Stage 8:** Threat Hunting, Sentinel Graph, Notebooks & Sentinel MCP Server (Lessons 62–73)
- **Stage 9:** SOAR Automation, Playbooks & Safe Response (Lessons 74–80)
- **Stage 10:** SOC Metrics, AI-Assisted Analysis, Scale & 5-Part Capstone (Lessons 81–93)

*(Legacy pre-2027 folders `modules/`, `practice/`, and `tests/` are preserved for reference while the 2027 stages build out.)*
