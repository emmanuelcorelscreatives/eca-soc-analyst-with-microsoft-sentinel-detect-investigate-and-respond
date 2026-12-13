"""Read-only verification of the supplied fictional evidence; never repair in place."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inspect-candidate', action='store_true',
                        help='compare supplied alternate path without editing the manifest')
    mode = parser.parse_args()
    try:
        manifest = json.loads((ROOT / 'manifest.json').read_text(encoding='utf-8'))
        name = 'evidence/auth-events.csv' if mode.inspect_candidate else manifest['file']
        if name not in {'evidence/auth-events.csv', 'exports/auth-events.csv'}:
            raise ValueError('path is outside this exercise inventory')
        path = ROOT / name
        if path.resolve() != path:
            raise ValueError('symlink not accepted')
        if not path.is_file():
            raise ValueError(f'Missing: {name}')
        raw = path.read_bytes()
        if hashlib.sha256(raw).hexdigest() != manifest['sha256']:
            raise ValueError('SHA-256 differs')
        ids = [row['EventId'] for row in csv.DictReader(io.StringIO(raw.decode('utf-8')))]
        if ids != manifest['expectedIds']:
            raise ValueError('ordered IDs differ')
        print(f'PASS: {name}, SHA-256 and ordered IDs agree ({len(ids)} rows)')
        return 0
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f'FAIL: {error}')
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
