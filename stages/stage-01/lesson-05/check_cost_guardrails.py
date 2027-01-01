#!/usr/bin/env python3
"""Check the planned zero-cost lab guardrails before any trial is started."""
import json
from pathlib import Path

def load():
    return json.loads(Path(__file__).with_name("lab_plan.json").read_text(encoding="utf-8"))

def main():
    plan = load()
    checks = [
        ("same Entra tenant", plan["same_entra_tenant"] is True),
        ("Azure spending limit on", plan["azure_spending_limit_on"] is True),
        ("pay-as-you-go upgrade off", plan["upgrade_to_pay_as_you_go"] is False),
        ("monthly budget is $20", plan["monthly_budget_usd"] == 20),
        ("budget alerts at 25, 50, 75, and 100 percent", plan["budget_alert_percents"] == [25, 50, 75, 100]),
        ("daily ingestion cap is 1 GB", plan["daily_ingestion_cap_gb"] == 1),
        ("recurring billing off", plan["recurring_billing_off"] is True),
        ("no commitment tier", plan["commitment_tier_selected"] is False),
        ("synthetic users only", plan["synthetic_users_only"] is True),
    ]
    print(f"{plan['company']}: planned lab guardrails")
    failed = []
    for label, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'} {label}")
        if not ok:
            failed.append(label)
    print(f"Guardrails passed: {len(checks) - len(failed)} of {len(checks)}")
    if failed:
        raise SystemExit(1)

if __name__ == "__main__":
    main()
