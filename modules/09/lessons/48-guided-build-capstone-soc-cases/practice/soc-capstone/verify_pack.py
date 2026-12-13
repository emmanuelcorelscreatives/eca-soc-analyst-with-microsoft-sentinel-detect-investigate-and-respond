from pathlib import Path
import csv
import json
import re
import sys
from datetime import datetime, timedelta

ROOT = Path(__file__).resolve().parent

def rows(name):
    with (ROOT / name).open(newline='', encoding='utf-8') as handle:
        return list(csv.DictReader(handle))

def when(value):
    return datetime.fromisoformat(value.replace('Z', '+00:00'))

def require(condition, message):
    if not condition:
        raise ValueError(message)

def main():
    required = [
        'START-HERE.md', 'plan/scope.md', 'evidence/01-auth.csv',
        'evidence/02-endpoint.csv', 'evidence/03-response.csv',
        'context/maintenance.csv', 'detection/settings.json',
        'detection/test.kql', 'detection/rule-spec.md',
        'cases/C-01.md', 'cases/C-02.md', 'decisions.md',
        'response.md', 'RECOVERY.md', 'HANDOVER.md'
    ]
    for name in required:
        require((ROOT / name).is_file(), f'missing file: {name}')
    auth = rows('evidence/01-auth.csv')
    endpoint = rows('evidence/02-endpoint.csv')
    maintenance = rows('context/maintenance.csv')
    response = rows('evidence/03-response.csv')
    require([r['EventId'] for r in auth] == [f'A{i:02}' for i in range(1, 7)], 'authentication inventory differs')
    require([r['EventId'] for r in endpoint] == ['E01', 'E02'], 'endpoint inventory differs')
    require([r['ContextId'] for r in maintenance] == ['M01'], 'maintenance inventory differs')
    require([r['ResponseId'] for r in response] == ['R01', 'R02'], 'response inventory differs')
    settings = json.loads((ROOT / 'detection/settings.json').read_text(encoding='utf-8'))
    enabled = settings['maintenance_exclusion']
    require(type(enabled) is bool, 'maintenance_exclusion must be true or false')
    query = (ROOT / 'detection/test.kql').read_text(encoding='utf-8')
    require(query.startswith(f'let ApplyMaintenanceException = {str(enabled).lower()};'), 'query and settings disagree')
    for table, records, fields in [
        ('Auth', auth, ('EventId', 'EventTime', 'Account', 'Host', 'IP', 'Result')),
        ('Endpoint', endpoint, ('EventId', 'EventTime', 'Account', 'Host', 'Process')),
        ('Maintenance', maintenance, ('Account', 'Host', 'StartTime', 'EndTime', 'Ticket')),
    ]:
        match = re.search(rf'let {table} = datatable\([^\n]+\)\s*\[(.*?)\];', query, re.S)
        require(match is not None, f'query omits {table} fixture')
        actual = [tuple(row) for row in csv.reader(
            re.sub(r'datetime\(([^)]+)\)', r'\1', match[1]).strip().splitlines(),
            skipinitialspace=True)]
        actual = [r[:-1] if len(r) == len(fields) + 1 and r[-1] == '' else r for r in actual]
        require(actual == [tuple(row[f] for f in fields) for row in records],
                f'{table} inline rows and evidence differ')
    for case_id, ids in {
        'C-01': ['A01', 'A02', 'A03', 'E01'],
        'C-02': ['A04', 'A05', 'A06', 'E02', 'M01']
    }.items():
        report = (ROOT / f'cases/{case_id}.md').read_text(encoding='utf-8')
        for source_id in ids:
            require(source_id in report, f'{case_id} omits {source_id}')
    response_text = (ROOT / 'response.md').read_text(encoding='utf-8')
    require(all(tag in response_text for tag in ['R01', 'R02', 'C-01']), 'response references differ')
    decision = (ROOT / 'decisions.md').read_text(encoding='utf-8')
    require(all(tag in decision for tag in ['C-01', 'C-02']), 'decision references differ')
    for name in required:
        text = (ROOT / name).read_text(encoding='utf-8')
        require(not any(marker in text for marker in ['BEGIN PRIVATE KEY', 'AccountKey=', 'SharedAccessSignature=']), f'possible secret in {name}')
    candidates = {}
    keys = {(r['Account'], r['Host'], r['IP']) for r in auth}
    for account, host, ip in keys:
        group = [r for r in auth if (r['Account'], r['Host'], r['IP']) == (account, host, ip)]
        failures = [r for r in group if r['Result'] == 'Failure']
        successes = [r for r in group if r['Result'] == 'Success']
        first = min(when(r['EventTime']) for r in group)
        last = max(when(r['EventTime']) for r in group)
        if len(failures) < 2 or not successes or last - first > timedelta(minutes=10):
            continue
        # All counted failures must precede the first counted success.
        if max(when(r['EventTime']) for r in failures) >= min(when(r['EventTime']) for r in successes):
            continue
        for event in endpoint:
            event_time = when(event['EventTime'])
            if (event['Account'] == account and event['Host'] == host
                and event['Process'] == 'powershell.exe'
                and last <= event_time <= last + timedelta(minutes=5)):
                case_id = {'noa@example.test': 'C-01', 'help@example.test': 'C-02'}.get(account)
                require(case_id is not None, f'unexpected account: {account}')
                candidates[case_id] = (account, host, first, event_time)
    require(set(candidates) == {'C-01', 'C-02'}, 'candidate inventory differs')
    retained = set(candidates)
    if enabled:
        for case_id, (account, host, first, event_time) in candidates.items():
            covered = any(
                row['Account'] == account and row['Host'] == host
                and bool(row['Ticket'].strip())
                and when(row['StartTime']) <= first
                and event_time <= when(row['EndTime'])
                for row in maintenance
            )
            if covered:
                retained.remove(case_id)
    print('CHECK: candidate cases ' + ', '.join(sorted(candidates)))
    print('CHECK: retained cases ' + ', '.join(sorted(retained)))
    expected = set(settings['expected_retained_cases'])
    require(retained == expected, f'expected retained {sorted(expected)}, got {sorted(retained)}')
    print('PASS: references, paired settings, and retained-case check')

try:
    main()
except (OSError, ValueError, KeyError, TypeError) as error:
    print(f'FAIL: {error}', file=sys.stderr)
    sys.exit(1)
