"""Read only pinned local fictional datatable literals; never execute KQL."""
import argparse
from collections import defaultdict
import csv
from datetime import datetime, timedelta, timezone
import hashlib
import io
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
MIN = timedelta(minutes=1)


def utc(value):
    return datetime.fromisoformat(value.rstrip('Z')).replace(tzinfo=timezone.utc)


def resource(lesson, index=1):
    return next(ROOT.glob(f'modules/*/lessons/{lesson:02d}-*/resources/{index:02d}-*'))


def tables(lesson, index=1):
    """Strict reader for this batch's literal string/datetime/long tables only."""
    text = resource(lesson, index).read_text(encoding='utf-8')
    blocks = re.findall(r'datatable\(([^)]+)\)\s*\[([^\]]*)\]', text)
    token = re.compile(r'''\s*(?:datetime\(([^)]+)\)|"([^"]*)"|'([^']*)'|(-?\d+))\s*(,|$)''')
    if not blocks or len(blocks) != text.count('datatable('):
        raise ValueError('missing or unsupported datatable block')
    for schema, block in blocks:
        fields = [v.strip().split(':') for v in schema.split(',')]
        pos, values = 0, []
        block = block.strip()
        while pos < len(block):
            match = token.match(block, pos)
            if not match or (match[5] and match.end() == len(block)):
                raise ValueError(f'unsupported literal or trailing comma at {pos}')
            date, double, single, integer, _ = match.groups()
            name, kind = fields[len(values) % len(fields)]
            if date is not None and kind == 'datetime':
                value = utc(date)
            elif (double is not None or single is not None) and kind == 'string':
                value = double if double is not None else single
            elif integer is not None and kind == 'long':
                value = int(integer)
            else:
                raise ValueError(f'wrong type for {name}')
            values.append(value)
            pos = match.end()
        if len(values) % len(fields):
            raise ValueError('incomplete literal row')
        yield [dict(zip((f[0] for f in fields), values[i:i+len(fields)]))
               for i in range(0, len(values), len(fields))]


def quality(expected, observed, start, end, cutoff):
    seen = defaultdict(list)
    for row in observed:
        if row['ArrivalTime'] <= cutoff:
            seen[row['Source'], row['EventId']].append(row)
    findings = {}
    for row in expected:
        key = row['Source'], row['EventId']
        copies = seen.pop(key, [])
        findings['/'.join(key)] = dict(
            seen=len(copies), missing=len(copies) < row['ExpectedCount'],
            duplicate=len(copies) > row['ExpectedCount'],
            late=sum(r['ArrivalTime'] - r['EventTime'] > 10 * MIN for r in copies),
            outside=sum(not start <= r['EventTime'] < end for r in copies),
            time_mismatch=sum(r['EventTime'] != row['ExpectedEventTime'] for r in copies))
    return dict(inventory=findings, unexpected=sorted('/'.join(key) for key in seen))


def reconcile(expected, observed):
    findings = {}
    for row in expected:
        key = row['EventId']
        copies = [r for r in observed if r['EventId'] == key]
        out = dict(copies=len(copies), status='MISSING')
        if copies:
            r = copies[0]
            if any(c != r for c in copies[1:]) or r['Batch'] != row['Batch']:
                out['status'] = 'CONFLICT'
            else:
                checked = (r['SourceEventTime'] if key == 'evt-103' and r['SourceRef'] == 'ref-103'
                           else r['TimeGenerated'])
                out.update(status='MATCH' if checked == row['ExpectedTime'] else 'TIME_MISMATCH',
                           checked=checked.isoformat(), stored=r['TimeGenerated'].isoformat(),
                           lag_minutes=(r['ArrivalTime'] - r['SourceEventTime']) // MIN)
        findings[key] = out
    return dict(raw=len(observed), distinct=len({r['EventId'] for r in observed}), findings=findings,
                unexpected=sorted({r['EventId'] for r in observed} - findings.keys()))


def pairs(auth, endpoint, minutes):
    candidates = [(a, e) for a in auth for e in endpoint if (a['User'], a['Host']) == (e['User'], e['Host'])]
    matched = [(a['AuthId'], e['EndpointId']) for a, e in candidates
               if timedelta(0) <= e['EndpointTime'] - a['AuthTime'] <= minutes * MIN]
    aa, ee = {a for a, _ in matched}, {e for _, e in matched}
    return dict(key_rows=len(candidates), pairs=matched, source_counts=[len(aa), len(ee)],
                unmatched_auth=sorted({a['AuthId'] for a in auth} - aa),
                unmatched_endpoint=sorted({e['EndpointId'] for e in endpoint} - ee))


def select(rows, time, identifier, start, end, matches, arrival=None, cutoff=None):
    if start >= end:
        raise ValueError('start must precede end')
    return [r[identifier] for r in sorted(rows, key=lambda r: (r[time], r[identifier]))
            if start <= r[time] < end and matches(r) and (arrival is None or r[arrival] <= cutoff)]


def hunt(auth, endpoint, approvals, start, end):
    """Per-success distinct failures in the preceding ten minutes; context is not attribution."""
    scoped = [r for r in auth if start <= r['EventTime'] <= end and r['SrcIp'] == '203.0.113.42']
    result = {}
    for s in scoped:
        if s['Outcome'] != 'Success':
            continue
        time = s['EventTime']
        keys = ('Account', 'Device')
        matches = lambda r: all(r[k] == s[k] for k in keys)
        failures = [r for r in scoped if matches(r) and r['Outcome'] == 'Failure'
                    and time - 10 * MIN <= r['EventTime'] < time]
        ids = sorted({r['EventId'] for r in failures})
        if len(ids) < 2:
            continue
        first = min(r['EventTime'] for r in failures)
        activities = {}
        for e in endpoint:
            when = e['EventTime']
            if matches(e) and time <= when <= min(end, time + 10 * MIN):
                activities[e['EventId']] = sorted({a['ApprovalRef'] for a in approvals
                    if matches(a) and a['ApprovalRef'].strip() and a['StartUtc'] <= first
                    and when <= a['EndUtc']})
        result[s['EventId']] = dict(failures=ids, activities=activities)
    return result


def evidence35(rows):
    fields = ('SelectionId', 'FixtureSource', 'RawEventId', 'EventTime', 'Account', 'Action')
    ids = ('HUNT-101', 'HUNT-102')
    selected = sorted((r for r in rows if r['SelectionId'] in ids and
                       utc('2026-10-14 09:00') <= r['EventTime'] < utc('2026-10-14 09:30')),
                      key=lambda r: r['EventTime'])
    out = io.StringIO(newline='')
    writer = csv.DictWriter(out, fieldnames=fields, lineterminator='\n')
    writer.writeheader()
    for row in selected:
        writer.writerow(dict(row, EventTime=row['EventTime'].isoformat().replace('+00:00', 'Z')))
    return out.getvalue().encode('utf-8')


def reassess(events, context, review_at):
    start, end = events[0]['EventTime'], events[-1]['EventTime']
    available = [r for r in context if r['Effective'] <= start and r['Recorded'] <= review_at]
    overlap = []
    for r in available:
        if r['Host'] != events[0]['Host'] or r['Source'] != 'Change schedule':
            continue
        m = re.fullmatch(r'Approved support window (\d{4}-\d\d-\d\d) (\d\d:\d\d) to (\d\d:\d\d)', r['Statement'])
        if not m:
            raise ValueError('unsupported schedule text')
        day, lo, hi = m.groups()
        if utc(f'{day} {lo}') <= end and start < utc(f'{day} {hi}'):
            overlap.append(r['ContextRef'])
    return dict(context=[r['ContextRef'] for r in available], overlaps=overlap,
                event_principals={r['EventRef']: r['PrincipalId'] or None for r in events})


def context33(lead, assets, identities):
    a = [r for r in assets if r['Host'] == lead['Host']]
    i = [r for r in identities if r['Account'] == lead['Account']]
    if len(a) > 1 or len(i) > 1:
        raise ValueError('ambiguous context keys; do not silently duplicate the lead')
    def age(row, field):
        return 'future' if row[field] > lead['EventUtc'] else ('stale' if lead['EventUtc'] - row[field] > 30 * timedelta(days=1) else 'within-review-window')
    return dict(asset=a[0]['AssetId'] if a else None, identity=i[0]['IdentityId'] if i else None,
                maintenance=bool(a and a[0]['Maintenance'].strip()),
                identity_age=age(i[0], 'IdentityAsOf') if i else 'absent',
                asset_age=age(a[0], 'AssetAsOf') if a else 'absent',
                host_matches=bool(i and lead['Host'] == i[0]['ExpectedHost']))


def indicator34(indicators, auth):
    return [(a['RecordId'], i['IndicatorId']) for a in auth for i in indicators
            if a['SourceIP'] == i['IP'] and i['ValidFrom'] <= a['EventTime'] <= i['ValidUntil']]


def report():
    result = {}
    expected, observed = tables(11)
    result['L11'] = quality(expected, observed, utc('2026-10-08 09:00'), utc('2026-10-08 09:30'), utc('2026-10-08 10:00'))
    result['L13'] = reconcile(*tables(13))
    auth, endpoint = tables(16)
    result['L16'] = {str(n): pairs(auth, endpoint, n) for n in (5, 2)}
    for index in (1, 2):
        rows, = tables(17, index)
        result[f'L17-{index}'] = select(rows, 'TimeGenerated', 'SourceEventId', utc('2026-10-01 09:00'), utc('2026-10-01 10:00'), lambda r: r['UserPrincipalName'] == 'alex@example.test')
    auth, = tables(18)
    endpoint, = tables(18, 2)
    result['L18'] = dict(auth=select(auth, 'EventTime', 'SourceEventId', utc('2026-10-28 09:00'), utc('2026-10-28 09:10'), lambda r: r['UserName'] == 'analyst.one@contoso.example', 'ArrivedAt', utc('2026-10-28 09:25')),
        endpoint={str(n): select(endpoint, 'EventTime', 'SourceEventId', utc('2026-10-28 09:00'), utc('2026-10-28 09:10'), lambda r: r['HostName'] == 'lab-win-07', 'ArrivedAt', utc(f'2026-10-28 09:{n}')) for n in (12, 25)})
    rows, repeated = tables(19)
    if rows != repeated:
        raise ValueError('L19 repeated fixtures differ')
    result['L19'] = {f'{source}-{end}-{cutoff}': select(rows, 'TimeGenerated', 'SourceId', utc('2026-10-20 10:00'), utc(f'2026-10-20 10:{end}'), lambda r: r['Source'] == source, 'AvailableAt', utc(f'2026-10-20 10:{cutoff}')) for source, end, cutoff in [('AuthFixture', '15', '20'), ('AuthFixture', '03', '20'), ('EndpointFixture', '15', '20'), ('EndpointFixture', '15', '25')]}
    lead, assets, identities = tables(33)
    result['L33'] = context33(lead[0], assets, identities)
    indicators, auth, _ = tables(34)
    result['L34'] = indicator34(indicators, auth)
    rows, = tables(35)
    raw = evidence35(rows)
    result['L35'] = dict(mode='LOCAL DERIVATIVE, NOT A PORTAL EXPORT', sha256=hashlib.sha256(raw).hexdigest(), csv=raw.decode())
    result['L36'] = hunt(*tables(36), utc('2026-11-02 09:00'), utc('2026-11-02 09:30'))
    events, context = tables(37)
    result['L37'] = {str(day): reassess(events, context, utc(f'2026-10-{day} 23:59')) for day in (20, 21)}
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    print(json.dumps(report(), indent=2))
