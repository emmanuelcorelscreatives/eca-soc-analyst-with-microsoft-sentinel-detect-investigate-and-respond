#!/usr/bin/env python3
"""Failure-first check: blocking only hashes does not stop the behavior."""
from map_attack_story import load_story, rank_indicator

def main():
    story = load_story()
    blocked = [e for e in story["events"] if e["indicator_type"] == "hash"]
    remaining = [e for e in story["events"] if e["indicator_type"] != "hash"]
    print(f"Hash-only blocks: {len(blocked)} of {len(story['events'])} events")
    print("Still possible after a hash block:")
    for event in remaining:
        level, label = rank_indicator(event["indicator_type"])
        print(f"  step {event['step']}: {event['technique_id']} ({label}, level {level})")
    ttps = [e for e in remaining if e["indicator_type"] == "ttp"]
    print(f"TTP path still open: {bool(ttps)}")

if __name__ == "__main__":
    main()
