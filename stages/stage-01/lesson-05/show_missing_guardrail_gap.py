#!/usr/bin/env python3
"""Failure-first check: a budget alert does not stop spending by itself."""
import json
from pathlib import Path

def main():
    plan = json.loads(Path(__file__).with_name("lab_plan.json").read_text(encoding="utf-8"))
    print("If the $20 budget were treated as a hard stop:")
    print("  budgets notify only; they do not stop resources")
    print("  cost reporting can lag 8-24 hours")
    print(f"Planned monthly budget: ${plan['monthly_budget_usd']}")
    print(f"Azure spending limit on: {plan['azure_spending_limit_on']}")
    print(f"Daily ingestion cap GB: {plan['daily_ingestion_cap_gb']}")
    print("Guardrail that still has to stay on: Azure spending limit")

if __name__ == "__main__":
    main()
