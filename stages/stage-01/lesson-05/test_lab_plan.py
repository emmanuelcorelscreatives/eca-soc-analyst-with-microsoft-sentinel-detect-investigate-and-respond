import json
from pathlib import Path

HERE = Path(__file__).parent

def test_guardrails_are_planned():
    plan = json.loads((HERE / "lab_plan.json").read_text(encoding="utf-8"))
    assert plan["same_entra_tenant"] is True
    assert plan["azure_spending_limit_on"] is True
    assert plan["upgrade_to_pay_as_you_go"] is False
    assert plan["monthly_budget_usd"] == 20
    assert plan["budget_alert_percents"] == [25, 50, 75, 100]
    assert plan["daily_ingestion_cap_gb"] == 1
    assert plan["recurring_billing_off"] is True
    assert plan["commitment_tier_selected"] is False

def test_budget_is_not_the_only_stop():
    plan = json.loads((HERE / "lab_plan.json").read_text(encoding="utf-8"))
    assert plan["azure_spending_limit_on"] is True
    assert plan["daily_ingestion_cap_gb"] == 1
