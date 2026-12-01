"""Exercise the actual --record-entry CLI against isolated target roots."""
from pathlib import Path
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile


def run(repo):
    repo = Path(repo).resolve()
    scripts = repo / '.github/scripts'
    sys.path.insert(0, str(scripts))
    spec = importlib.util.spec_from_file_location('entry_roots_consumer', scripts / 'verify_dossier_quotations.py')
    quotes = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(quotes)
    from measure_citation_drift import FACES, FIRST_READ
    callers = [face for face in FACES if FIRST_READ.search(face)]
    actual_entries = quotes.entry_quotes(str(repo))
    source_path = repo / 'LICENSES/ACD-1.4.txt'
    source_bytes = source_path.read_bytes()
    source_text = source_bytes.decode()
    # Reuse an actual dossier quote and its actual frozen text as the positive input.
    quote = next(q for q in sorted(actual_entries) if len(q) >= 50 and '"' not in q
                 and re.fullmatch(r'[A-Za-z ,;.\'-]+', q) and quotes.norm(q) in quotes.norm(source_text))
    missing = quote + ' This trailing test sentence is absent from the supplied source.'
    original = '# Temporary probe manifest only\n0123456789abcdef\n'
    cases = [
        ('new submission part with missing quote', 'SUBMISSION-MATERIALS-ADDITIONAL.md', None, True, False, False),
        ('new reviewer part with missing quote', 'REVIEWERS-ADDITIONAL.md', None, True, False, False),
        ('new version entry with missing quote', 'ACD-9.8.submission-appendix.md', None, True, False, False),
        ('known entry with missing quote', 'SUBMISSION-MATERIALS.md', None, True, False, False),
        ('new part verified in target text', 'SUBMISSION-MATERIALS-ADDITIONAL.md', 'base', True, False, False),
        ('new part verified only in cache', 'SUBMISSION-MATERIALS-ADDITIONAL.md', 'cache', True, False, False),
        ('ordinary outward document stays outside entry scope', 'ACD-1.0.against.md', None, False, False, False),
        ('target bottleneck part remains included', 'ACD-OSI-BOTTLENECKS-ADDITIONAL.md', None, True, False, False),
        ('practitioner questions remain included', 'QUESTIONS-FOR-PRACTITIONERS.md', None, True, False, False),
        ('caller-only file need not exist in another root', 'SUBMISSION-MATERIALS-ADDITIONAL.md', 'base', True, True, False),
        ('historical changelist stays excluded', 'ACD-9.8.submission-CHANGELIST.md', None, False, False, False),
        ('same quote in two target-only parts remains one key', 'SUBMISSION-MATERIALS-ADDITIONAL.md', 'cache', True, False, True),
    ]
    results = []
    for label, filename, location, included, omit_caller, duplicate in cases:
        with tempfile.TemporaryDirectory(prefix='acd-entry-roots-') as temp:
            root = Path(temp) / 'target'
            lic = root / 'LICENSES'
            lic.mkdir(parents=True)
            for face in [*callers, 'QUESTIONS-FOR-PRACTITIONERS.md']:
                (lic / face).write_text('')
            if omit_caller:
                (lic / 'ADOPTING.md').unlink()
            (lic / filename).write_text('*"' + (quote if location else missing) + '"*\n')
            if duplicate:
                (lic / 'REVIEWERS-ADDITIONAL.md').write_text('*"' + quote + '"*\n')
            cache = Path(temp) / 'cache'
            cache.mkdir()
            if location == 'base':
                (lic / source_path.name).write_bytes(source_bytes)
            elif location == 'cache':
                (cache / 'probe.txt').write_bytes(source_bytes)
            manifest = root / '.github/scripts/entry_quotes_verified.txt'
            manifest.parent.mkdir(parents=True)
            manifest.write_text(original)
            before = {str(p.relative_to(temp)): hashlib.sha256(p.read_bytes()).hexdigest()
                      for p in Path(temp).rglob('*') if p.is_file() and p != manifest}
            env = {**os.environ, 'DOSSIER_ARCHIVE_CACHE': str(cache), 'DOSSIER_EXTRA_SOURCES': '', 'PYTHONDONTWRITEBYTECODE': '1'}
            proc = subprocess.run([sys.executable, str(scripts / 'verify_dossier_quotations.py'),
                                   '--record-entry', '--root', str(root)], cwd=temp,
                                  env=env, capture_output=True, text=True, timeout=30)
            observed = re.search(r'入口の引用 (\d+) 件:', proc.stdout)
            count = int(observed[1]) if observed else None
            rejected = included and location is None
            want_manifest = original if rejected else ('# Temporary probe manifest only\n' +
                              (quotes.entry_key(quote) if included and location == 'cache' else '') + '\n')
            after = {str(p.relative_to(temp)): hashlib.sha256(p.read_bytes()).hexdigest()
                     for p in Path(temp).rglob('*') if p.is_file() and p != manifest}
            assert before == after, label
            good = proc.returncode == int(rejected) and count == int(included) and manifest.read_text() == want_manifest
            results.append({'case': label, 'correct': good, 'returncode': proc.returncode,
                            'expected_returncode': int(rejected), 'quotes': count, 'expected_quotes': int(included),
                            'manifest_matches': manifest.read_text() == want_manifest,
                            'manifest_unchanged': manifest.read_text() == original,
                            'source_files_unchanged': before == after,
                            'stdout': proc.stdout, 'stderr': proc.stderr})
    assert hashlib.sha256(source_path.read_bytes()).hexdigest() == hashlib.sha256(source_bytes).hexdigest()
    return {'repo': str(repo), 'correct': sum(r['correct'] for r in results), 'total': len(results),
            'actual_entry_count': len(actual_entries),
            'actual_entry_sha256': hashlib.sha256(json.dumps(actual_entries, sort_keys=True).encode()).hexdigest(),
            'actual_positive_quote': quote, 'actual_source_sha256': hashlib.sha256(source_bytes).hexdigest(),
            'cases': results}


if __name__ == '__main__':
    if sys.argv[1:] not in ([], ['--help'], ['-h']):
        raise SystemExit('usage: _selftest_entry_roots.py')
    if sys.argv[1:]:
        print(__doc__)
        raise SystemExit(0)
    report = run(Path(__file__).resolve().parents[2])
    for case in report['cases']:
        if not case['correct']:
            print(json.dumps(case, ensure_ascii=False))
    print(f"entry roots self-test: {report['correct']} / {report['total']} passed")
    raise SystemExit(report['correct'] != report['total'])
