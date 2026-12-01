#!/usr/bin/env python3
"""本文類似で同率の条を番号で選ばないことを、一時入力の実CLIで確かめる。"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def exercise(repo: Path) -> dict:
    scripts = repo / '.github/scripts'
    sys.path.insert(0, str(scripts))
    spec = importlib.util.spec_from_file_location('matching_consumer', scripts / 'make_redline.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    source_sha = hashlib.sha256((scripts / 'make_redline.py').read_bytes()).hexdigest()
    same = 'Alpha beta gamma delta.'
    other = 'Orange purple yellow green.'
    cases = [
        ('unique match', {'15.2': same}, {'15.5': same}, {}, {'15.2': '15.5'}),
        ('one old two identical new', {'15.2': same}, {'15.5': same, '15.6': same}, {}, None),
        ('one old two equal nonidentical new', {'15.2': same},
         {'15.5': 'Alpha beta gamma sigma.', '15.6': 'Alpha beta gamma omega.'}, {}, None),
        ('reversed candidate insertion order', {'15.2': same},
         {'15.6': 'Alpha beta gamma omega.', '15.5': 'Alpha beta gamma sigma.'}, {}, None),
        ('two old one new', {'15.2': same, '15.3': same}, {'15.5': same}, {}, None),
        ('two by two tie', {'15.2': same, '15.3': same}, {'15.5': same, '15.6': same}, {}, None),
        ('independent equal scores', {'15.2': same, '15.3': other},
         {'15.5': same, '15.6': other}, {}, {'15.2': '15.5', '15.3': '15.6'}),
        ('threshold included', {'15.2': 'red blue'},
         {'15.5': 'red green', '15.6': 'red yellow'}, {}, None),
        ('below threshold ignored', {'15.2': 'red blue green'},
         {'15.5': 'red orange violet', '15.6': 'red black white'}, {}, {}),
        ('explicit correspondence resolves old tie', {'15.2': same},
         {'15.5': same, '15.6': same}, {'15.2': '15.5'}, {}),
        ('explicit correspondence consumes target', {'15.2': same, '15.3': same},
         {'15.5': same, '15.6': same}, {'15.2': '15.5'}, {'15.3': '15.6'}),
        ('higher score consumes competing edges', {'15.2': 'red blue', '15.3': 'red blue green'},
         {'15.5': 'red blue', '15.6': 'red blue yellow'}, {}, {'15.2': '15.5', '15.3': '15.6'}),
        ('other sections excluded', {'15.2': same}, {'16.5': same, '16.6': same}, {}, {}),
        ('no old remainder', {}, {'15.5': same}, {}, {}),
        ('no new remainder', {'15.2': same}, {}, {}, {}),
    ]
    results = []
    for name, old, new, mapping, expected in cases:
        try:
            actual = {o: n for o, (n, _ratio) in module.match_leftovers(old, new, mapping).items()}
            correct = expected is not None and actual == expected
            detail = actual
        except ValueError as error:
            correct = expected is None and 'ambiguous clause text matches' in str(error)
            detail = str(error)
        results.append(dict(case=name, layer='function', correct=correct, detail=detail))

    with tempfile.TemporaryDirectory(prefix='acd-redline-matching-') as directory:
        root = Path(directory)
        dest = root / '.github/scripts'
        lic = root / 'LICENSES'
        dest.mkdir(parents=True)
        lic.mkdir()
        for name in ('make_redline.py', 'moved_clauses.py'):
            shutil.copyfile(scripts / name, dest / name)
        old_file, new_file = lic / 'ACD-1.0.txt', lic / 'ACD-1.4.txt'
        table = lic / 'ACD-1.1-CHANGELIST.md'
        env = {**os.environ, 'PYTHONDONTWRITEBYTECODE': '1'}

        def text(version: str, clauses: dict) -> str:
            # 題名 (Version / Short identifier) は区切り線の下に置く —— version_of は区切り線より下の題名だけを読む (5916)
            return ('-' * 80 + '\nAdaptive Commons Dedication\nVersion ' + version + '\nShort identifier: ACD-' + version
                    + '\n15. CONSTRUCTION\n'
                    + ''.join('  ' + key + ' ' + value + '\n' for key, value in clauses.items())
                    + 'END OF TERMS\n')

        for index, (name, old, new, mapping, expected) in enumerate(cases[:13]):
            old_file.write_text(text('1.0', old))
            new_file.write_text(text('1.4', new))
            table.write_text('## 0.5 Correspondence\n\n| 1.0 | 1.1 | Meaning |\n|---|---|---|\n'
                             + ''.join(f'| {key} | {mapping.get(key) or "—"} | fixture |\n' for key in old))
            before = {p: hashlib.sha256(p.read_bytes()).hexdigest() for p in root.rglob('*') if p.is_file()}
            modes = [[], ['--changed-only'], ['--context', '8']] if index in (1, 2, 4) else [[]]
            for options in modes:
                result = subprocess.run([sys.executable, str(dest / 'make_redline.py'), *options,
                                         str(old_file), str(new_file)], cwd=root, env=env,
                                        capture_output=True, text=True)
                stable = all(p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest() == h
                             for p, h in before.items())
                if expected is None:
                    correct = (result.returncode == 2 and not result.stdout
                               and 'ambiguous clause text matches' in result.stderr
                               and '->' in result.stderr)
                else:
                    correct = result.returncode == 0 and 'Summary:' in result.stdout and not result.stderr
                results.append(dict(case=name + ' ' + ' '.join(options), layer='CLI',
                                    correct=correct and stable, rc=result.returncode,
                                    inputs_unchanged=stable,
                                    detail=result.stderr if expected is None else result.stdout[-180:]))
    assert hashlib.sha256((scripts / 'make_redline.py').read_bytes()).hexdigest() == source_sha
    return dict(total=len(results), passed=sum(r['correct'] for r in results), results=results,
                consumer_sha256=source_sha, original_consumer_unchanged=True,
                scope='Synthetic temporary clauses and real redline CLI; no licence, gate or reading records changed.')


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument('repo', nargs='?', type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument('--json', action='store_true')
    args = parser.parse_args()
    result = exercise(args.repo.resolve())
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"redline text matching self-test: {result['passed']} / {result['total']} passed")
        for row in result['results']:
            if not row['correct']:
                print(json.dumps(row, ensure_ascii=False))
    return int(result['passed'] != result['total'])


if __name__ == '__main__':
    raise SystemExit(main())
