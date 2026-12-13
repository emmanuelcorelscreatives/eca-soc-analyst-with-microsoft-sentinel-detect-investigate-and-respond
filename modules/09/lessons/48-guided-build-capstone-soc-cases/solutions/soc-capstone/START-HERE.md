# Start here
1. Read plan/scope.md for the controlled scope, inventory, gaps, access, and cost boundary.
2. Check evidence/01-auth.csv, evidence/02-endpoint.csv, and context/maintenance.csv before reading conclusions.
3. Review detection/test.kql and detection/settings.json together. detection/rule-spec.md describes deployment prerequisites, not a deployed rule.
4. Run `python .\verify_pack.py` from this folder; on a system using python3, run `python3 ./verify_pack.py`. A nonzero exit means do not hand over as checked.
5. Read cases/C-01.md, cases/C-02.md, decisions.md, evidence/03-response.csv, and response.md.
6. Read RECOVERY.md and HANDOVER.md. Record a repeated successful check only after performing it.
Stage map: lab and data plan = plan/scope.md; onboarding and quality = evidence inventory and verifier; investigation queries = detection/test.kql; detection = detection/rule-spec.md and decisions.md; incident investigation = cases; hunt and enrichment = context/maintenance.csv and case alternatives; bounded response = response files; capstone = this guide, recovery, and handover.
All identities, addresses, records, and outcomes here are synthetic. Do not add secrets or live exports to a shared copy.
