# Lesson 4: Ethics, Legal Boundaries & Rules of Engagement for SOC Labs (2027)

Offline lab for SOC Analyst with Microsoft Sentinel 2027. No Azure trial is required.

## Files

- `roe_checklist.json` — seven required lab rules of engagement for Northstar Meridian Logistics.
- `sign_roe_checklist.py` — prints the checklist and records that all seven required rules are accepted.
- `sample_data.json` — five samples classified as synthetic, public, or restricted.
- `classify_sample_data.py` — classifies each sample and reports whether it may enter the lab.
- `show_restricted_upload_gap.py` — failure-first check that restricted real logs must not be uploaded.
- `test_lab_ethics.py` — pytest checks for the required rules and the restricted samples.

## Run

```bash
git remote -v && git log -1 --oneline && ls
cd stages/stage-01/lesson-04 && pwd && ls -la
python3 sign_roe_checklist.py
python3 classify_sample_data.py
python3 show_restricted_upload_gap.py
pytest -v
```
