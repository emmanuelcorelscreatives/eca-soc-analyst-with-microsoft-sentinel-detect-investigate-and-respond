# Offline Sentinel SOC practice

Use only this repository's fictional records. You need Python 3.9+ (standard library), a text editor, and an empty disposable folder. No portal, account, packages, credentials, connectors, ingestion, external lookups, rule deployment, or live actions. This is a supplementary local route, not a replacement for the course’s Sentinel/KQL/portal work. Product instructions remain subject to their own prerequisites, permissions and authorized hosted environment; local results cannot satisfy hosted acceptance checks. KQL is supplied for inspection; the Python checks below are local reference calculations, not a Kusto engine.

## Exercise route and worked checks

| Stage | Do first | Expected result / solution |
| --- | --- | --- |
| 2 — Plan | Mark the fictional case inventory in the lesson 6 plan and identify which items are not collected locally. | Worksheet disposition: static inline or local-file sources only; no workspace access needed and no ingestion cost; not a connector or RBAC acceptance test. |
| 3 — Data quality | Follow [lesson 12 setup](modules/03/lessons/12-guided-build-data-onboarding-and-quality/README.md), then reconcile lesson 13's inline rows by ID and source timestamp. | Lesson 12: 4 unique rows (auth 2, endpoint 2), with hash and inventory agreement. Lesson 13: 4 raw rows but 3 IDs; `evt-102` has 2 identical copies; `evt-103` has 62-minute source-to-arrival lag and its checked time is 10:10 UTC; `evt-104` remains missing. Do not repair raw evidence. |
| 4 — Investigation | Compare the auth/endpoint lesson timelines using their bounded time and stated join key. Review absent matches separately from delayed evidence. | A join shows only relationships allowed by its keys. An empty result is not proof of no activity; write down the window, source visibility and filter that produced it. |
| 5 — Detection | Predict lesson 25's baseline and same-source results before calculating them. | Baseline: P04 with P01–03, B04 with B01–03, R04 with R01–03. Same-source: P04 only. The benign lookalike drops out, but so does the rotating-source case. Do not call that a universal improvement. Lesson 25 is a new fixture and a different behavior from lesson 24's account/IP failure count. |
| 6 — Case investigation | Review lesson 27 Q0 through Q4; use UTC `[09:00,09:35)` and compare exact fixture IDs. | Q0: A01 E02 A03 E04 E05 A06 E07; Q1: A01 E02 E05 A06; Q2: E02 E05 E07; Q3: E02 E05; Q4: A01 A03. A08 is outside scope. A01 does not identify LAB-PC-07, and a shared address does not identify one actor. |
| 7 — Hunt and enrichment | Annotate one supplied indicator with the matching source ID, row time and address meaning rather than resolving it against any external system. | Keep an alternative explanation and evidence gap. A fixture indicator match is not live reputation, ownership or proof of compromise. |
| 8 — Response | Follow the [tabletop solution](modules/08/lessons/43-challenge-and-review-bounded-response-automation/solutions/tabletop.md). | The denial never changes the fictional target; a properly bound approval adds one marker in a paper trace, and the paper rollback removes only that marker. No incident or automation run is claimed. |
| 9 — Capstone | Follow [lesson 48](modules/09/lessons/48-guided-build-capstone-soc-cases/README.md), then [lesson 49](modules/09/lessons/49-challenge-and-review-capstone-soc-cases/README.md). | Preserve the initial failure; change analysis/settings or a verified pointer, never original telemetry. Record two unchanged reruns and qualify conclusions. |

From the repository root, run `python3 -B tests/test_offline.py`. This exercises the checked fixture route, selected lesson 25/27 logic, and the capstone/reviewer positive and negative paths. Assess actual observations separately from this answer key. Paper review is not an ingestion, rule-scheduling, tenant, or playbook test.

## Extended fixture review

Lessons 11/13, 16–19 and 33–37 now have a [dedicated offline reference model, setup, corrections and worked solutions](practice/fixture-review/README.md). Run `python3 -B tests/test_fixture_review.py` from the repository root; Python calculations are not KQL execution. Original downloads remain preserved.
