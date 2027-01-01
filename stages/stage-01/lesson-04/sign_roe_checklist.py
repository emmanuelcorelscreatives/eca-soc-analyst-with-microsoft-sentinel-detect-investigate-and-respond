#!/usr/bin/env python3
"""Print and sign the Northstar Meridian lab rules-of-engagement checklist."""
import json
from pathlib import Path

def load():
    return json.loads(Path(__file__).with_name("roe_checklist.json").read_text(encoding="utf-8"))

def main():
    data = load()
    print(f"{data['company']}: lab rules of engagement")
    for rule in data["rules"]:
        mark = "REQUIRED" if rule["required"] else "OPTIONAL"
        print(f"{rule['id']} [{mark}] {rule['rule']}")
    missing = [r["id"] for r in data["rules"] if r["required"] is not True]
    if missing:
        print("Unsigned required rules:", ", ".join(missing))
        raise SystemExit(1)
    print(f"Signed by {data['analyst']}: {len(data['rules'])} of {len(data['rules'])} required rules accepted")
    print("Lab authorization: isolated course lab only")

if __name__ == "__main__":
    main()
