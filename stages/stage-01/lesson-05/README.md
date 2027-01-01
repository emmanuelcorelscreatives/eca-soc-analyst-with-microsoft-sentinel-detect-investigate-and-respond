# Lesson 5: Lab Environment Planning and Cost Guardrails (2027)

Offline planning lab for SOC Analyst with Microsoft Sentinel 2027. This lesson checks the planned zero-cost guardrails. It does not start an Azure, Microsoft Sentinel, or Microsoft 365 trial.

## Files

- `lab_plan.json` — planned guardrails for the Northstar Meridian Logistics lab.
- `check_cost_guardrails.py` — prints PASS or FAIL for each planned guardrail.
- `show_missing_guardrail_gap.py` — failure-first check that a budget alert does not stop spending by itself.
- `test_lab_plan.py` — pytest checks for the planned guardrails.

## Run

```bash
git remote -v && git log -1 --oneline && ls
cd stages/stage-01/lesson-05 && pwd && ls -la
python3 check_cost_guardrails.py
python3 show_missing_guardrail_gap.py
pytest -v
```
