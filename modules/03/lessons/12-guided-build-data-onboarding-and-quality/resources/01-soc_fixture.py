SOC Analyst with Microsoft Sentinel: Detect, Investigate and Respond — Lesson 12: Guided build: Data onboarding and quality
Resource: soc_fixture.py
Purpose: Create one recent controlled fixture, its inventory and scoped verification queries; upload the unchanged fixture through an existing lab ingestion route.

import argparse
import getpass
import hashlib
import json
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path

FIXTURE = Path('fixture.json')
INVENTORY = Path('inventory.json')
RECEIPT = Path('upload_receipt.json')
QUERY_FILES = ('schema.kql', 'counts.kql', 'rows.kql', 'duplicates.kql')

def save_new(path, data):
    with path.open('x', encoding='utf-8') as handle:
        json.dump(data, handle, indent=2)
        handle.write('\n')

def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def prepare():
    names = (FIXTURE, INVENTORY, RECEIPT, *(Path(n) for n in QUERY_FILES))
    if any(p.exists() for p in names):
        raise SystemExit('Use an empty exercise folder; keep earlier run files intact.')
    base = datetime.now(timezone.utc).replace(second=0, microsecond=0) - timedelta(minutes=20)
    run = 'lab-' + uuid.uuid4().hex[:12]
    specifications = [
        ('AUTH-001', 'auth', 'alex@example.invalid', 'lab-host-01', 0),
        ('AUTH-002', 'auth', 'alex@example.invalid', 'lab-host-01', 2),
        ('END-001', 'endpoint', 'alex@example.invalid', 'lab-host-01', 5),
        ('END-002', 'endpoint', 'alex@example.invalid', 'lab-host-01', 7),
    ]
    rows = [dict(EventId=eid, RunId=run, Source=source, Actor=actor,
                 Host=host, EventTime=(base + timedelta(minutes=offset)).isoformat().replace('+00:00', 'Z'))
            for eid, source, actor, host, offset in specifications]
    save_new(FIXTURE, rows)
    digest = sha256(FIXTURE)
    save_new(INVENTORY, {
        'RunId': run, 'ExpectedTotal': 4, 'ExpectedBySource': {'auth': 2, 'endpoint': 2},
        'ExpectedEvents': [{'EventId': r['EventId'], 'Source': r['Source'],
                            'EventTime': r['EventTime']} for r in rows],
        'FixtureFile': str(FIXTURE), 'FixtureSHA256': digest,
        'TimeZone': 'UTC'
    })
    lower = (base - timedelta(minutes=30)).isoformat().replace('+00:00', 'Z')
    upper = (base + timedelta(hours=1)).isoformat().replace('+00:00', 'Z')
    scope = (f'SocLabEvents_CL\n| where TimeGenerated >= datetime({lower}) '
             f'and TimeGenerated < datetime({upper})\n| where RunId == "{run}"')
    queries = {
        'schema.kql': 'SocLabEvents_CL\n| getschema\n',
        'counts.kql': scope + ('\n| summarize Rows=count(), First=min(TimeGenerated), Last=max(TimeGenerated), '
            'TimestampMismatches=countif(TimeGenerated != todatetime(EventTime)), '
            'Incomplete=countif(isempty(EventId) or isempty(RunId) or isempty(Source) '
            'or isempty(Actor) or isempty(Host) or isempty(EventTime)) by Source\n| order by Source asc\n'),
        'rows.kql': scope + ('\n| project EventId, Source, EventTime, TimeGenerated, Actor, Host, '
            'IngestedAt=ingestion_time()\n| order by EventId asc\n'),
        'duplicates.kql': scope + ('\n| summarize Copies=count() by EventId\n'
            '| where Copies != 1\n| order by EventId asc\n'),
    }
    for name, query in queries.items():
        Path(name).write_text(query, encoding='utf-8')
    print('RunId:', run)
    print('Expected: 4 records; auth=2; endpoint=2')
    print('fixture.json SHA-256:', digest)
    print('Created inventory.json and four scoped .kql files.')

def upload(args):
    if RECEIPT.exists():
        raise SystemExit('A receipt exists. Check Logs before considering another send.')
    if not FIXTURE.exists() or not INVENTORY.exists():
        raise SystemExit('Prepare the fixture first.')
    inventory = json.loads(INVENTORY.read_text(encoding='utf-8'))
    if sha256(FIXTURE) != inventory['FixtureSHA256']:
        raise SystemExit('fixture.json differs from the saved inventory hash.')
    rows = json.loads(FIXTURE.read_text(encoding='utf-8'))
    if len(rows) != 4 or any(r['RunId'] != inventory['RunId'] for r in rows):
        raise SystemExit('Fixture and inventory do not describe the same run.')
    newest = max(datetime.fromisoformat(r['EventTime'].replace('Z', '+00:00')) for r in rows)
    if datetime.now(timezone.utc) - newest > timedelta(hours=23):
        raise SystemExit('Event times are too old for this exercise. Preserve this run and prepare a new folder.')
    from azure.identity import ClientSecretCredential
    from azure.monitor.ingestion import LogsIngestionClient
    tenant = input('Directory (tenant) ID: ').strip()
    client_id = input('Application (client) ID: ').strip()
    secret = getpass.getpass('Application client secret (hidden): ')
    credential = ClientSecretCredential(tenant_id=tenant, client_id=client_id,
                                        client_secret=secret)
    client = LogsIngestionClient(endpoint=args.endpoint.rstrip('/'), credential=credential)
    try:
        client.upload(rule_id=args.rule, stream_name=args.stream, logs=rows)
    finally:
        client.close()
        credential.close()
    save_new(RECEIPT, {
        'RunId': inventory['RunId'], 'FixtureSHA256': inventory['FixtureSHA256'],
        'WorkspaceName': args.workspace, 'Endpoint': args.endpoint,
        'DcrImmutableId': args.rule, 'Stream': args.stream,
        'SubmittedAtUTC': datetime.now(timezone.utc).isoformat(),
        'Observation': 'Upload call returned without exception; verify rows in workspace Logs.'
    })
    print('Upload call returned. Check the four scoped queries in Logs.')

parser = argparse.ArgumentParser()
action = parser.add_mutually_exclusive_group(required=True)
action.add_argument('--prepare', action='store_true')
action.add_argument('--upload', action='store_true')
parser.add_argument('--endpoint')
parser.add_argument('--rule')
parser.add_argument('--stream')
parser.add_argument('--workspace')
args = parser.parse_args()
if args.prepare:
    prepare()
else:
    if not all((args.endpoint, args.rule, args.stream, args.workspace)):
        parser.error('--upload requires --endpoint, --rule, --stream and --workspace')
    upload(args)


Verified course plan date: 2026-11-04