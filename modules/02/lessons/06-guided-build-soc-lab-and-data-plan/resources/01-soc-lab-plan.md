SOC Analyst with Microsoft Sentinel: Detect, Investigate and Respond — Lesson 6: Guided build: SOC lab and data plan
Resource: soc-lab-plan.md
Purpose: Editable example lab plan. Replace bracketed fields with your previously recorded configuration and approved limits.

# SOC lab and data plan
Status: planning only; no fixture events loaded
Reviewed: [enter review date]

## Environment
Subscription ID: [copy from workspace record]
Resource group: [copy from workspace record]
Log Analytics workspace: [copy from workspace record]
Workspace ID: [copy if recorded]
Region: [copy from workspace record]
Microsoft Sentinel enabled: [recorded value or pending verification]
Portal used: [Microsoft Defender portal / Azure portal / both]
Portal workspace visibility: pending verification
Subscription owner or team: [record]
Configuration record location: [record]

## Monitoring questions and candidate evidence
Q1: Several failed sign-ins for one synthetic account followed by a success from the same example address?
Candidate source: auth-fixture.csv
Needed fields: event ID, event time, account, source address, result
Q2: Script start followed by outbound connection on one synthetic host?
Candidate source: endpoint-fixture.csv
Needed fields: event ID, event time, host, activity type, process or connection detail

## Visibility gaps and scope
Q1 omitted source: multifactor challenge records; sign-in outcome cannot establish challenge activity
Q2 omitted sources: domain-name resolution and network-proxy records; connection address cannot establish service or intent
Expected fixture row absent after load: investigate as a quality discrepancy
Scope: synthetic records only; no production identities or hosts; no claim of complete surrounding activity

## Authorized access
Read check: Microsoft Sentinel Reader; principal [record]; assignment scope [record]; approver [record]; workspace visibility pending verification
Fixture loading: authorization required; proposed principal [record]; required task and scope [record]; approver [record]
Effective access checked against other assignments: [record or pending]
Secrets: not stored in this plan

## Cost and retention limits
Illustrative monthly spending authorization: $25; replace with approved amount
Illustrative total fixture-ingestion target: under 100 MB; replace with approved allowance
Workspace retention setting: [copy from configuration record]
Optional automation: off
Budget alert threshold and recipient: [record if configured]
Preload cost reviewer: [record]
If projected use exceeds authorization: pause and seek approval

## Planned cases and template references
CASE-A / Q1: A01-A06; 6 expected; auth-fixture.csv
CASE-H / Q2: H01-H02; 2 expected; endpoint-fixture.csv
CASE-C / Q1 benign control: C01-C02; 2 expected; auth-fixture.csv
Total: 10 expected, 0 observed or verified in this plan
Blank evidence template: [record existing file location]
Blank investigation template: [record existing file location]
Inventory location: case-inventory.csv

## Preload handoff check
[ ] Workspace and configuration record can be identified.
[ ] Each question points to a planned source and an explicit visibility gap.
[ ] Planned IDs and per-case counts agree with the inventory.
[ ] Authorized principal, scope, approver, and pending checks are recorded.
[ ] Approved cost and retention decisions replace illustrative or blank values.
[ ] Blank case templates are referenced without being filled as findings.

Verified course plan date: 2026-11-04