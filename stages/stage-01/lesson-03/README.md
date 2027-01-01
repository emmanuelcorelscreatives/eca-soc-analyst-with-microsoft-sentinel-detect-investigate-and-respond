# Lesson 3: Attacker Models — Cyber Kill Chain, MITRE ATT&CK, Pyramid of Pain & MITRE D3FEND (2027)

Offline lab for SOC Analyst with Microsoft Sentinel 2027. No Azure trial is required.

## Files

- `attack_story.json` — five synthetic Northstar Meridian Logistics events from phishing to ransomware.
- `map_attack_story.py` — maps each event to a Kill Chain stage, ATT&CK technique, and Pyramid of Pain level.
- `show_hash_only_gap.py` — failure-first check that a hash-only block stops 1 of 5 events and leaves the TTP path open.
- `test_attack_story.py` — pytest checks for the mapping and the Pyramid ranking.
- `Lesson_03_Cheat_Sheet.pdf` — one-page lesson cheat sheet.

## Run

```bash
git remote -v && git log -1 --oneline && ls
cd stages/stage-01/lesson-03 && pwd && ls -la
python3 map_attack_story.py
python3 show_hash_only_gap.py
pytest -v
```

Copy-pasteable commands and the line-by-line explanation are in [COMMANDS_AND_EXPLANATIONS.md](../../../COMMANDS_AND_EXPLANATIONS.md).
