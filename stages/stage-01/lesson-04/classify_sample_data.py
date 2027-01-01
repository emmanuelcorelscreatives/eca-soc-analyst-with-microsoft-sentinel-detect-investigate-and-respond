#!/usr/bin/env python3
"""Classify sample data as synthetic, public, or restricted before it enters the lab."""
import json
from pathlib import Path

ALLOWED = {"synthetic", "public"}

def load():
    return json.loads(Path(__file__).with_name("sample_data.json").read_text(encoding="utf-8"))

def classify(sample):
    label = sample["classification"]
    if label not in {"synthetic", "public", "restricted"}:
        raise ValueError(f"unknown classification: {label}")
    return label

def main():
    data = load()
    print(f"{data['company']}: sample data classification")
    counts = {"synthetic": 0, "public": 0, "restricted": 0}
    for sample in data["samples"]:
        label = classify(sample)
        counts[label] += 1
        decision = "allowed in lab" if label in ALLOWED else "blocked from lab"
        print(f"{sample['id']} {sample['name']} | {label} | {decision}")
    print(f"Counts: synthetic {counts['synthetic']}, public {counts['public']}, restricted {counts['restricted']}")

if __name__ == "__main__":
    main()
