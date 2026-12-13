"""Bounded stdlib checks against only staged fictional evidence."""
import csv
from datetime import datetime, timedelta
import json
import re
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


def lesson(number):
    return next(ROOT.glob(f'modules/*/lessons/{number:02d}-*'))


def run(cwd, script, *args):
    return subprocess.run([sys.executable, '-B', str(script), *args], cwd=cwd,
                          text=True, capture_output=True, timeout=10)


def data_rows(resource, marker):
    text = resource.read_text(encoding='utf-8').split(marker, 1)[1].split('];', 1)[0].split('[', 1)[1]
    return list(csv.reader(re.sub(r'datetime\(([^)]+)\)', r'\1', text).strip().splitlines(), skipinitialspace=True))


class OfflineTests(unittest.TestCase):
    def test_onboarding(self):
        with tempfile.TemporaryDirectory() as tmp:
            script = lesson(12) / 'practice/soc_fixture.py'
            self.assertEqual(run(tmp, script, '--prepare').returncode, 0)
            fixture = Path(tmp) / 'fixture.json'
            saved = fixture.read_bytes()
            self.assertEqual(run(tmp, script, '--prepare').returncode, 1)
            self.assertEqual(fixture.read_bytes(), saved)
            self.assertIn('PASS: local hash', run(tmp, script, '--check').stdout)
            fixture.write_bytes(saved + b' ')
            result = run(tmp, script, '--check')
            self.assertEqual(result.returncode, 1)
            self.assertIn('hash differs', result.stderr)

    def test_changed_detection(self):
        rows = data_rows(next(lesson(25).glob('resources/01-*')), 'let Auth = datatable')
        parsed = [(id_, datetime.fromisoformat(time.replace('Z', '+00:00')), account, ip, outcome)
                  for id_, time, account, ip, outcome, *_ in rows]

        def matches(same_source):
            result = {}
            for id_, time, account, ip, outcome in parsed:
                if outcome != 'Success':
                    continue
                ids = {fid for fid, ft, fa, fi, fo in parsed if
                       fo == 'Failure' and fa == account and (fi == ip or not same_source)
                       and time - timedelta(minutes=10) <= ft <= time}
                if len(ids) >= 3:
                    result[id_] = ids
            return result

        self.assertEqual(len(parsed), 12)
        self.assertEqual(matches(False), {f'{p}04': {f'{p}0{i}' for i in range(1, 4)} for p in 'PBR'})
        self.assertEqual(matches(True), {'P04': {'P01', 'P02', 'P03'}})

    def test_pivot_keys_and_window(self):
        rows = data_rows(next(lesson(27).glob('resources/01-*')), 'let Events = datatable')
        rows = [r for r in rows if '2026-10-20T09:00:00Z' <= r[1] < '2026-10-20T09:35:00Z']
        self.assertEqual([r[0] for r in rows], 'A01 E02 A03 E04 E05 A06 E07'.split())
        alex = lambda r: r[3] == 'alex@contoso.example'
        device = lambda r: r[4] == 'LAB-PC-07'
        for predicate, expected in [(alex, 'A01 E02 E05 A06'), (device, 'E02 E05 E07'),
                                    (lambda r: alex(r) and device(r), 'E02 E05'),
                                    (lambda r: r[5:7] == ['198.51.100.44', 'Sign-in source'], 'A01 A03')]:
            self.assertEqual([r[0] for r in rows if predicate(r)], expected.split())

    def test_capstone_failure_and_clean_repeat(self):
        starter = lesson(48) / 'practice/soc-capstone'
        solution = lesson(48) / 'solutions/soc-capstone'
        fail = run(starter, starter / 'verify_pack.py')
        self.assertEqual(fail.returncode, 1)
        self.assertIn('retained cases C-01, C-02', fail.stdout)
        first = run(solution, solution / 'verify_pack.py')
        second = run(solution, solution / 'verify_pack.py')
        self.assertEqual((first.returncode, second.returncode), (0, 0))
        self.assertEqual(first.stdout, second.stdout)
        self.assertIn('retained cases C-01\n', second.stdout)
        for p in starter.rglob('*.csv'):
            self.assertEqual(p.read_bytes(), (solution / p.relative_to(starter)).read_bytes())
        with tempfile.TemporaryDirectory() as tmp:
            copy = Path(tmp) / 'pack'
            shutil.copytree(solution, copy)
            query = copy / 'detection/test.kql'
            text = query.read_text()
            query.write_text(text.replace('Exception = true', 'Exception = false'))
            fail = run(copy, copy / 'verify_pack.py')
            self.assertIn('query and settings disagree', fail.stderr)
            query.write_text(text)
            query.write_text(text.replace('198.51.100.24', '198.51.100.99'))
            drift = run(copy, copy / 'verify_pack.py')
            self.assertEqual(drift.returncode, 1)
            self.assertIn('inline rows and evidence differ', drift.stderr)
            query.write_text(text)
            auth = copy / 'evidence/01-auth.csv'
            changed = auth.read_text().replace('09:02:00Z', '09:05:30Z')
            auth.write_text(changed)
            query.write_text(text.replace('09:02:00Z', '09:05:30Z'))
            fail = run(copy, copy / 'verify_pack.py')
            self.assertEqual(fail.returncode, 1)
            self.assertIn('candidate inventory differs', fail.stderr)

    def test_reviewer(self):
        with tempfile.TemporaryDirectory() as tmp:
            copy = Path(tmp) / 'review'
            shutil.copytree(lesson(49) / 'practice', copy)
            manifest = copy / 'manifest.json'
            original = manifest.read_bytes()
            fail = run(copy, copy / 'verify.py')
            self.assertEqual(fail.returncode, 1)
            self.assertIn('Missing: exports/auth-events.csv', fail.stdout)
            self.assertEqual(run(copy, copy / 'verify.py', '--inspect-candidate').returncode, 0)
            self.assertEqual(manifest.read_bytes(), original)
            doc = json.loads(original)
            doc['file'] = 'evidence/auth-events.csv'
            manifest.write_text(json.dumps(doc))
            for _ in range(2):
                self.assertEqual(run(copy, copy / 'verify.py').returncode, 0)
            evidence = copy / doc['file']
            evidence.write_bytes(evidence.read_bytes() + b'\n')
            fail = run(copy, copy / 'verify.py')
            self.assertEqual(fail.returncode, 1)
            self.assertIn('SHA-256 differs', fail.stdout)


if __name__ == '__main__':
    unittest.main(verbosity=2)
