"""Reference-model checks, not a KQL interpreter or tenant execution."""
import copy
import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location('review', Path(__file__).resolve().parents[1] / 'practice/fixture-review/review.py')
r = importlib.util.module_from_spec(spec)
spec.loader.exec_module(r)


class ReviewTests(unittest.TestCase):
    def test_quality_snapshot_and_unexpected(self):
        expected, observed = r.tables(11)
        def check(rows):
            return r.quality(expected, rows, r.utc('2026-10-08 09:00'), r.utc('2026-10-08 09:30'), r.utc('2026-10-08 10:00'))
        out = check(observed)
        self.assertEqual(out['inventory']['AuthFixture/AUTH-01']['seen'], 2)
        self.assertEqual(out['inventory']['AuthFixture/AUTH-02']['late'], 1)
        self.assertTrue(out['inventory']['EndpointFixture/END-01']['missing'])
        changed = copy.deepcopy(observed)
        changed[0]['EventTime'] = r.utc('2026-10-08 09:30')
        self.assertEqual(check(changed)['inventory']['AuthFixture/AUTH-01']['outside'], 1)
        self.assertEqual(check(changed)['inventory']['AuthFixture/AUTH-01']['time_mismatch'], 1)
        changed.append(dict(changed[0], EventId='EXTRA'))
        self.assertEqual(check(changed)['unexpected'], ['AuthFixture/EXTRA'])
        changed[2]['ArrivalTime'] = r.utc('2026-10-08 10:01')
        self.assertTrue(check(changed)['inventory']['AuthFixture/AUTH-02']['missing'])

    def test_reconciliation_does_not_mix_conflicts(self):
        expected, observed = r.tables(13)
        out = r.reconcile(expected, observed)
        self.assertEqual((out['raw'], out['distinct']), (4, 3))
        self.assertEqual(out['findings']['evt-102']['copies'], 2)
        self.assertEqual(out['findings']['evt-103']['lag_minutes'], 62)
        self.assertEqual(out['findings']['evt-104']['status'], 'MISSING')
        changed = copy.deepcopy(observed)
        changed[2]['SourceRef'] = 'DIFFERENT'
        self.assertEqual(r.reconcile(expected, changed)['findings']['evt-102']['status'], 'CONFLICT')
        changed[3]['SourceRef'] = 'UNKNOWN'
        self.assertEqual(r.reconcile(expected, changed)['findings']['evt-103']['status'], 'TIME_MISMATCH')

    def test_join_cardinality_and_boundaries(self):
        auth, endpoint = r.tables(16)
        five, two = r.pairs(auth, endpoint, 5), r.pairs(auth, endpoint, 2)
        self.assertEqual(five['key_rows'], 13)
        self.assertEqual(five['pairs'], [('A01','E01'), ('A01','E02'), ('A02','E01'), ('A02','E02'), ('A03','E03'), ('A04','E04')])
        self.assertEqual(five['source_counts'], [4, 4])
        self.assertEqual(five['unmatched_auth'], ['A05'])
        self.assertEqual(five['unmatched_endpoint'], ['E05'])
        self.assertEqual(two['pairs'], [('A02','E01'), ('A02','E02'), ('A03','E03')])
        changed = copy.deepcopy(endpoint)
        changed[0]['EndpointTime'] = auth[0]['AuthTime'] - r.MIN
        self.assertNotIn(('A01','E01'), r.pairs(auth, changed, 5)['pairs'])

    def test_timelines_reuse_and_arrival(self):
        out = r.report()
        self.assertEqual(out['L17-1'], ['AUTH-001','AUTH-002'])
        self.assertEqual(out['L17-1'], out['L17-2'])
        self.assertEqual(out['L18']['auth'], ['A-100','A-101','A-102'])
        self.assertEqual(out['L18']['endpoint'], {'12':['E-200','E-201'], '25':['E-200','E-201','E-202']})
        self.assertEqual(list(out['L19'].values()), [['AUTH-101'], [], [], ['END-201']])
        rows, = r.tables(17)
        args = (rows, 'TimeGenerated', 'SourceEventId', r.utc('2026-10-01 09:12'), r.utc('2026-10-01 09:14'), lambda x: True)
        self.assertEqual(r.select(*args), ['AUTH-001'])
        with self.assertRaises(ValueError):
            r.select(rows, 'TimeGenerated', 'SourceEventId', args[4], args[3], lambda x: True)

    def test_context_stale_absent_future_and_ambiguous(self):
        lead, assets, identities = r.tables(33)
        out = r.context33(lead[0], assets, identities)
        self.assertEqual(out['identity_age'], 'stale')
        self.assertFalse(out['maintenance'])
        self.assertFalse(out['host_matches'])
        self.assertEqual(r.context33(lead[0], [], [])['identity_age'], 'absent')
        changed = copy.deepcopy(identities)
        changed[0]['IdentityAsOf'] = lead[0]['EventUtc'] + r.MIN
        self.assertEqual(r.context33(lead[0], assets, changed)['identity_age'], 'future')
        with self.assertRaises(ValueError):
            r.context33(lead[0], assets * 2, identities)

    def test_indicator_inclusive_validity_not_attribution(self):
        indicators, auth, assets = r.tables(34)
        self.assertEqual(r.indicator34(indicators, auth), [(f'AUTH-{n}', 'SYN-IP-07') for n in (402,403,404)])
        self.assertEqual(assets[0]['PublicIP'], indicators[0]['IP'])
        changed = copy.deepcopy(auth)
        changed[1]['EventTime'] = indicators[0]['ValidUntil']
        self.assertIn(('AUTH-402','SYN-IP-07'), r.indicator34(indicators, changed))
        changed[1]['EventTime'] += r.MIN
        self.assertNotIn(('AUTH-402','SYN-IP-07'), r.indicator34(indicators, changed))

    def test_preserved_selection(self):
        rows, = r.tables(35)
        raw = r.evidence35(rows)
        self.assertEqual(raw, r.evidence35(rows))
        self.assertEqual(len(raw.decode().splitlines()), 3)
        self.assertIn(b'evt-101', raw)
        self.assertNotIn(b'evt-103', raw)
        changed = copy.deepcopy(rows)
        changed[1]['EventTime'] = r.utc('2026-10-14 09:30')
        self.assertNotIn(b'evt-102', r.evidence35(changed))

    def test_hunt_narrow_window_distinct_ids_and_context(self):
        auth, endpoint, approved = r.tables(36)
        def check(a=auth, e=endpoint, p=approved):
            return r.hunt(a, e, p, r.utc('2026-11-02 09:00'), r.utc('2026-11-02 09:30'))
        out = check()
        self.assertEqual(set(out), {'A-103','A-106'})
        self.assertEqual(out['A-103'], {'failures':['A-101','A-102'], 'activities':{'E-201':[]}})
        self.assertEqual(out['A-106']['activities'], {'E-202':['C-301']})
        changed = copy.deepcopy(auth)
        changed[0]['EventTime'] = r.utc('2026-11-02 09:00')
        changed[1]['EventTime'] = r.utc('2026-11-02 09:01')
        changed[2]['EventTime'] = r.utc('2026-11-02 09:12')
        self.assertNotIn('A-103', check(changed))
        self.assertNotIn('A-103', check([auth[0], auth[0], *auth[2:]]))
        changed = copy.deepcopy(approved)
        changed[0]['EndUtc'] = r.utc('2026-11-02 09:15')
        self.assertEqual(check(p=changed)['A-106']['activities'], {'E-202':[]})
        changed[0]['ApprovalRef'] = ' '
        self.assertEqual(check(p=changed)['A-106']['activities'], {'E-202':[]})

    def test_reassessment_effective_vs_known(self):
        events, context = r.tables(37)
        initial = r.reassess(events, context, r.utc('2026-10-20 23:59'))
        later = r.reassess(events, context, r.utc('2026-10-21 23:59'))
        self.assertNotIn('ID-NEW', initial['context'])
        self.assertIn('ID-NEW', later['context'])
        self.assertEqual(later['overlaps'], ['CHG-22'])
        self.assertEqual(later['event_principals'], {'AUTH-17':'U-144', 'END-09':None, 'NET-03':None})
        changed = copy.deepcopy(context)
        changed[3]['Effective'] = r.utc('2026-10-21')
        changed[4]['Statement'] = 'Approved support window 2026-10-20 11:00 to 11:30'
        revised = r.reassess(events, changed, r.utc('2026-10-21 23:59'))
        self.assertNotIn('ID-NEW', revised['context'])
        self.assertEqual(revised['overlaps'], [])
        self.assertEqual(revised['event_principals'], later['event_principals'])


if __name__ == '__main__':
    unittest.main(verbosity=2)
