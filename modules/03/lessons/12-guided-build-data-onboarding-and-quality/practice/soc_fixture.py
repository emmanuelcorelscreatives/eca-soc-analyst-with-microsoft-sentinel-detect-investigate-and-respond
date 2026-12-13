"""Local-only fictional telemetry. No network, credentials, ingestion or live action."""
import argparse
import hashlib
import json
from pathlib import Path

BASE = "2026-10-20T09:"

def prepare():
    names = ("fixture.json", "inventory.json", "counts.kql", "rows.kql")
    if any(Path(name).exists() for name in names):
        raise SystemExit("Use an empty exercise folder; keep earlier run files intact.")
    rows = [dict(EventId=eid, RunId="offline-fictional-12", Source=source,
                 Actor="alex@example.invalid", Host="lab-host-01",
                 EventTime=BASE + minute + ":00Z")
            for eid, source, minute in [("AUTH-001", "auth", "00"),
                ("AUTH-002", "auth", "02"), ("END-001", "endpoint", "05"),
                ("END-002", "endpoint", "07")]]
    fixture = Path("fixture.json")
    fixture.write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")
    inventory = dict(RunId="offline-fictional-12", ExpectedTotal=4,
                     ExpectedBySource={"auth": 2, "endpoint": 2},
                     FixtureSHA256=hashlib.sha256(fixture.read_bytes()).hexdigest(),
                     ExpectedEvents=rows, Mode="STATIC FICTIONAL LOCAL ONLY")
    Path("inventory.json").write_text(json.dumps(inventory, indent=2) + "\n", encoding="utf-8")
    data = 'let Events = datatable(EventId:string, Source:string, EventTime:datetime) [\n'
    data += ',\n'.join('"{EventId}", "{Source}", datetime({EventTime})'.format(**r) for r in rows)
    data += '\n];\nEvents\n'
    Path("counts.kql").write_text(data + '| summarize Rows=count() by Source\n', encoding="utf-8")
    Path("rows.kql").write_text(data + '| order by EventId asc\n', encoding="utf-8")
    print("LOCAL ONLY: 4 fictional records; auth=2; endpoint=2; no ingestion attempted")

def check():
    fixture = Path("fixture.json")
    inventory = json.loads(Path("inventory.json").read_text(encoding="utf-8"))
    rows = json.loads(fixture.read_text(encoding="utf-8"))
    if hashlib.sha256(fixture.read_bytes()).hexdigest() != inventory["FixtureSHA256"]:
        raise SystemExit("FAIL: fixture hash differs; preserve both files")
    if rows != inventory["ExpectedEvents"] or len(rows) != 4:
        raise SystemExit("FAIL: event inventory differs")
    if len({r["EventId"] for r in rows}) != 4:
        raise SystemExit("FAIL: duplicate event IDs")
    if {s: sum(r["Source"] == s for r in rows) for s in ("auth", "endpoint")} != {"auth": 2, "endpoint": 2}:
        raise SystemExit("FAIL: source counts differ")
    print("PASS: local hash, four unique IDs, exact rows, auth=2; endpoint=2")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--prepare", action="store_true")
    action.add_argument("--check", action="store_true")
    args = parser.parse_args()
    prepare() if args.prepare else check()
