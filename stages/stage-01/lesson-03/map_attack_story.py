#!/usr/bin/env python3
"""Map the Northstar Meridian phishing-to-ransomware story onto attacker models."""
import json
from pathlib import Path

PYRAMID = {
    "hash": (1, "Hash values"),
    "ip": (2, "IP addresses"),
    "domain": (3, "Domain names"),
    "network_artifact": (4, "Network/host artifacts"),
    "host_artifact": (4, "Network/host artifacts"),
    "tool": (5, "Tools"),
    "ttp": (6, "TTPs"),
}

def load_story():
    path = Path(__file__).with_name("attack_story.json")
    return json.loads(path.read_text(encoding="utf-8"))

def rank_indicator(indicator_type):
    if indicator_type not in PYRAMID:
        raise ValueError(f"unknown indicator type: {indicator_type}")
    return PYRAMID[indicator_type]

def main():
    story = load_story()
    print(f"{story['company']}: {story['story']}")
    for event in story["events"]:
        level, label = rank_indicator(event["indicator_type"])
        print(
            f"{event['step']}. {event['kill_chain']} | {event['attack_tactic']} "
            f"{event['technique_id']} | {event['indicator']} -> Pyramid {level}: {label}"
        )
    hardest = max(story["events"], key=lambda e: rank_indicator(e["indicator_type"])[0])
    print(f"Hardest indicator to change: {hardest['indicator']} ({hardest['technique_id']})")

if __name__ == "__main__":
    main()
