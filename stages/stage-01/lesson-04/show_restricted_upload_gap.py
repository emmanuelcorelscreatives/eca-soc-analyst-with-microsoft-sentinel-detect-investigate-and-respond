#!/usr/bin/env python3
"""Failure-first check: a restricted real log must not be uploaded to the lab."""
import json
from pathlib import Path

def main():
    data = json.loads(Path(__file__).with_name("sample_data.json").read_text(encoding="utf-8"))
    restricted = [s for s in data["samples"] if s["classification"] == "restricted"]
    print("If every file were treated as safe to upload:")
    for sample in restricted:
        print(f"  would upload restricted sample {sample['id']} {sample['name']} ({sample['origin']})")
    print(f"Restricted samples blocked: {len(restricted)} of {len(data['samples'])}")
    print("Rule broken by unrestricted upload:", "ROE-04")

if __name__ == "__main__":
    main()
