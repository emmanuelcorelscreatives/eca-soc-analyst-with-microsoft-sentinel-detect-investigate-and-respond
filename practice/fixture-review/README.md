# Offline fixture review — lessons 11, 13, 16–19, 33–37

## Setup and boundary

Python 3.9+ standard library only. From the **repository root** run:

```sh
python3 -B practice/fixture-review/review.py
python3 -B tests/test_fixture_review.py
```

The first command prints JSON to stdout; no file or network is changed. It reads the existing fictional datatable literals directly from preserved resource downloads. The reader accepts only the limited string/datetime/long syntax present in this batch; it is **not a KQL parser or executor**. The second command checks expected results and counterexamples entirely in memory. Current practice never opens a tenant, uses a real indicator lookup, launches a process named in telemetry, or executes a response. Python reference calculations do not demonstrate Microsoft product behavior.

Run with a 30-second wall-clock limit if available (`timeout 30s python3 -B tests/test_fixture_review.py` on Linux). Each fixture is tiny; stop and investigate unexpected hangs rather than using unbounded retries. To repeat earlier coverage, run `python3 -B tests/test_offline.py` (its subprocesses each have a ten-second timeout). Keep scratch folders under your own local course folder. No Python packages need installing.

## Exercise, answer key and corrections

Predict each result before running the report. Retain observed JSON separately from these expected answers. Mutations in the test suite are disposable in-memory copies; never rewrite original fictional evidence to obtain a pass.

### L11 — Quality checks

Expected inventory: AUTH-01 seen 2 (duplicate), AUTH-02 seen 1 with one copy over ten minutes late, END-01 seen 0 (missing), END-02 seen 1 without a timing/count finding. The observation cutoff includes arrivals at the cutoff; the event window includes 09:00 and excludes 09:30 UTC.

**Correction/limit:** the archived left join is an expected-inventory audit, not a complete unexpected-record or timestamp-equality audit. Its `ExpectedEventTime` output alone does not compare observed timestamps to the inventory. The offline successor separately reports `unexpected` keys and `time_mismatch` counts. A matching count cannot prove matching content. `missing` is a snapshot result, not evidence of deletion. No source record is created for END-01.

### L13 — Reconciliation

Expected raw 4, distinct IDs 3; evt-102 copies 2, otherwise identical; evt-103 stored 11:10, attributable source 10:10, lag 62 minutes; evt-104 missing. The checked view matches three expected IDs and leaves the fourth unresolved.

**Correction:** do not carry the archived independent `min(...)` projections into changed fixtures: different minima can synthesize a row that never existed. This successor only collapses copies if **every supplied field agrees**, requires batch agreement, and otherwise reports `CONFLICT` without choosing a time. The evt-103 source-time adjustment is explicitly limited to the supplied evt-103/ref-103 relationship, not a general trust policy. Raw source rows remain unchanged. Unexpected IDs are listed separately. Altering one duplicate's SourceRef is a conflict, not a supported deduplication.

### L16 — Join cardinality

Key-only User+Host match yields 13 pairs. With inclusive delay `[0,5 minutes]`: A01/E01, A01/E02, A02/E01, A02/E02, A03/E03, A04/E04: six pairs, four distinct auth and four distinct endpoint IDs; unmatched A05/E05. At two minutes: A02/E01, A02/E02, A03/E03; unmatched auth A01/A04/A05 and endpoint E04/E05. Negative delays do not qualify. Pair counts are not unique source-event counts or proof of causation. The archived five-minute expected counts agree; no source correction was needed.

### L17 — Reusable filters

Original and annotated literal fixtures both select AUTH-001 and AUTH-002 in the default window/account. Start is inclusive and end exclusive: `[09:12,09:14)` selects only AUTH-001. Invalid reversed/empty windows are rejected by this local model instead of being interpreted as evidence of no activity. Exact account matching and projected source IDs are retained.

### L18–19 — Event versus observation time

L18 auth: A-100/A-101/A-102; endpoint at 09:12 cutoff: E-200/E-201; at 09:25: E-200/E-201/E-202. E-202's event was at 09:07 but its supplied arrival is 09:20. This is not a measured ingestion delay.

L19 auth original/restored: AUTH-101; narrowed end 10:03: empty. Endpoint cutoff 10:20: empty; cutoff 10:25: END-201. END-202 stays outside the event window despite being available earlier. Change one bound at a time and restore it before the final record. Source visibility, event-window exclusion and simulated arrival cutoff are three different explanations; empty results do not establish absence of activity. The repeated literal tables in L19 are checked for exact equality.

### L33 — Context gaps and freshness

Lead E-033 matches asset A-17 by Host and identity I-04 by Account. Missing maintenance text is an unknown, not a denial of maintenance. I-04 is older than 30 days at the event; its expected host LAB-BLD-02 differs from LAB-WS-17. The asset is within the illustrative 30-day review window, not independently verified current.

**Correction:** archived code has no explicit future-context flag and does not reject duplicate context keys. The successor separately marks future/stale/absent records and rejects ambiguous duplicate lookups. It does not turn the stale identity's expected hours into an authorization restriction. Matching labels do not establish the initiating principal.

### L34 — Indicator match versus attribution

Inclusive validity bounds match AUTH-402/AUTH-403/AUTH-404 to SYN-IP-07. Surrounding rows AUTH-401 and AUTH-405 have other addresses. The supplied asset entry describes the same address as vpn-gw-01, VPN gateway; this is competing fictional context, not a live ownership lookup. An event at exactly ValidUntil matches the archived inclusive `between`; one minute later does not. No reputation service was consulted. Neither the feed's hostile-address claim nor the asset description establishes a user, compromise or a reason to act.

### L35 — Local evidence derivative, not portal export

The report renders a deterministic UTF-8 CSV with LF line endings: two data rows HUNT-101/evt-101 and HUNT-102/evt-102, preserving all six projected fields. HUNT-103 is excluded. It prints the CSV bytes' SHA-256 beside their content; repeat output should be unchanged. Actual portal CSV formatting may differ, so do not use this digest to claim byte equality with a portal export.

**Correction:** fill the manifest execution application as `Python local reference model`, workspace/export/transfer as `NOT RUN`, source as `preserved inline synthetic fixture`, and extraction time only if you actually save a derivative. A digest here is a local identity check, not an independently authenticated source or chain-of-custody attestation. Retain original query/resource bytes and keep any redaction under a distinct name.

### L36 — Narrowed defensive hunt

Retained fixture successes A-103 and A-106 have failures A-101/A-102 and A-104/A-105 respectively. E-201 is subsequent activity for the first; no matching approval is supplied. E-202 is subsequent activity for the second, with supplied coverage C-301. A-107 is outside the hunt interval. Process/activity strings are descriptions only and never run.

**Correction:** the archived interval aggregate counts every failure in the interval and compares first success only to last failure. It therefore does not establish that *each* counted failure is within ten minutes before that success (the original notes already disclose this limit). The successor evaluates each success against **distinct failure IDs** in its preceding ten minutes, strictly before success, on account+device+lead IP. It preserves the archived inclusive overall hunt interval. Endpoint activity must follow success within ten minutes and stay inside that interval; missing activity is an empty relationship, not an exoneration. Approval must match account/device, have a nonblank reference, and cover first selected failure through the associated activity. Multiple matching contexts are collected rather than used to duplicate a verdict. An expired/blank approval is not coverage. These are candidate relationships, not confirmed attack or authorization evidence. No real response action is proposed or taken.

### L37 — Reassessment without rewriting events

As known by October 20, available event-effective context is AS-OLD, ID-OLD, CHG-22; the newer rows were not recorded until October 21. Retrospectively on October 21, AS-NEW/ID-NEW also apply from October 19. A retrospective record is not something known earlier. CHG-22 overlaps the case, but support is only a plausible alternative.

Changed-input exercise: changing ID-NEW Effective to October 21 removes its event-time applicability; changing CHG-22 to 11:00–11:30 removes overlap. AUTH-17 still names U-144; END-09 and NET-03 still lack principal IDs. **Finding remains unresolved attribution**, without asserting that an event-time ID-NEW mapping or overlapping support window exists. Context is returned with provenance; it is never copied into missing event principal fields. The schedule reader intentionally accepts only this fixture's same-day textual format; it is not a general calendar/approval validator. No automatic newest-row selection or actor assignment is made.

## Runtime and evidence limits

The original KQL has been read and compared to these Python reference calculations but never executed in Kusto/Sentinel. This batch covers these bounded synthetic inputs and selected changed-input controls, not all KQL operators, cloud permissions, connector schemas, scheduling, ingestion, product-version semantics, or every lesson in the course. Paper findings are not a deployed detection, product screenshot, approval record or actual response execution. Treat any future product execution as separate work outside this authorization.
