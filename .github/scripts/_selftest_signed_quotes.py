"""Exercise signed numeric quotations through the actual offline verifier CLI."""
from pathlib import Path
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(repo, verifier=None):
    repo = Path(repo).resolve()
    scripts = repo / '.github/scripts'
    verifier = Path(verifier).resolve() if verifier else scripts / 'verify_dossier_quotations.py'
    sys.path.insert(0, str(scripts))
    spec = importlib.util.spec_from_file_location('signed_quotes_consumer', verifier)
    quotes = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(quotes)
    actual = '+1 or -1 if we also deprecate any license without an explicit patent grant'
    dossier = repo / 'LICENSES/ACD-1.0.review-precedents.md'
    assert '*"' + actual + '"*' in dossier.read_text()
    source_paths = sorted((repo / 'LICENSES/rounds').glob('2012-03-license-review-cc0-straw-poll-observed-*of2.txt'))
    assert len(source_paths) == 2
    sources = {p.name: p.read_bytes() for p in source_paths}
    assert '+1 or\n\n-1 if we also deprecate any license without an explicit patent grant.' in ''.join(b.decode() for b in sources.values())
    manifest = scripts / 'entry_quotes_verified.txt'
    protected = {str(p.relative_to(repo)): digest(p) for p in [dossier, manifest, *source_paths]}
    entries = quotes.entry_quotes(str(repo))
    entry_keys = {q: quotes.entry_key(q) for q in entries}
    synthetic = 'The panel recorded -2 votes for this proposal.'
    cases = [
        ('actual Nelson conditional vote', None, actual, True),
        ('actual negative vote changed to positive', None, actual.replace('-1', '+1'), False),
        ('actual positive vote changed to negative', None, actual.replace('+1', '-1'), False),
        ('actual two vote signs exchanged', None, actual.replace('+1 or -1', '-1 or +1'), False),
        ('actual conditional negative sign omitted', None, actual.replace('-1', '1'), False),
        ('actual vote number changed', None, actual.replace('-1', '-2'), False),
        ('actual Unicode minus remains equivalent', None, actual.replace('-1', '−1'), True),
        ('actual quote keeps ordinary line folding', None, actual.replace('explicit patent', 'explicit\npatent'), True),
        ('synthetic unchanged negative number', synthetic, synthetic, True),
        ('synthetic negative number changed to positive', synthetic, synthetic.replace('-2', '+2'), False),
        ('synthetic signed decimal changes polarity', 'The reported score was +0.5 after review.', 'The reported score was -0.5 after review.', False),
        ('synthetic sign inside parentheses changes polarity', 'The recorded vote was (+1) after review.', 'The recorded vote was (-1) after review.', False),
        ('ordinary hyphenated words still fold', 'The ordinary follow-up requires a case-by-case review.', 'The ordinary follow up requires a case by case review.', True),
        ('ordinary version separators still fold', 'The text of ACD-1.4 remains available for review.', 'The text of ACD 1 4 remains available for review.', True),
        ('ordinary date separators still fold', 'The record dated 2026-11-23 remains available for review.', 'The record dated 2026 11 23 remains available for review.', True),
        ('synthetic unchanged unsigned number', 'The panel recorded 2 votes for this proposal.', 'The panel recorded 2 votes for this proposal.', True),
        ('ordinary mismatch is still unconfirmed', synthetic, 'The panel recorded a different outcome for this proposal.', False),
    ]
    results = []
    for label, source, quote, expected in cases:
        with tempfile.TemporaryDirectory(prefix='acd-signed-quotes-') as temp:
            root = Path(temp) / 'target'
            lic = root / 'LICENSES'
            rounds = lic / 'rounds'
            rounds.mkdir(parents=True)
            if source is None:
                for name, data in sources.items():
                    (rounds / name).write_bytes(data)
            else:
                (rounds / 'synthetic-source.txt').write_text(source)
            (lic / 'ACD-1.0.review-precedents.md').write_text('# Temporary quotation probe\n\n*"' + quote + '"*\n')
            cache = Path(temp) / 'cache'
            cache.mkdir()
            before = {str(p.relative_to(temp)): digest(p) for p in Path(temp).rglob('*') if p.is_file()}
            env = {**os.environ, 'DOSSIER_ARCHIVE_CACHE': str(cache), 'DOSSIER_EXTRA_SOURCES': '',
                   'DOSSIER_ALL': '1', 'PYTHONDONTWRITEBYTECODE': '1', 'PYTHONPATH': str(scripts)}
            proc = subprocess.run([sys.executable, str(verifier), '--all-italics', '--root', str(root)],
                                  cwd=temp, env=env, capture_output=True, text=True, timeout=30)
            counts = re.search(r'確認できた: (\d+)\s+確認できない: (\d+)', proc.stdout)
            observed = tuple(map(int, counts.groups())) if counts else None
            after = {str(p.relative_to(temp)): digest(p) for p in Path(temp).rglob('*') if p.is_file()}
            expected_counts = (int(expected), int(not expected))
            good = proc.returncode == 0 and not proc.stderr and observed == expected_counts and before == after
            results.append({'case': label, 'correct': good, 'expected_counts': expected_counts,
                            'observed_counts': observed, 'returncode': proc.returncode,
                            'input_files_unchanged': before == after, 'quote': quote,
                            'stdout': proc.stdout, 'stderr': proc.stderr})
    assert protected == {name: digest(repo / name) for name in protected}
    return {'repo': str(repo), 'verifier': str(verifier), 'verifier_sha256': digest(verifier),
            'correct': sum(r['correct'] for r in results), 'total': len(results),
            'actual_entry_count': len(entries),
            'actual_entry_key_map_sha256': hashlib.sha256(json.dumps(entry_keys, sort_keys=True).encode()).hexdigest(),
            'protected_files_sha256': protected, 'protected_files_unchanged': True, 'cases': results}


if __name__ == '__main__':
    if sys.argv[1:] not in ([], ['--help'], ['-h']):
        raise SystemExit('usage: _selftest_signed_quotes.py')
    if sys.argv[1:]:
        print(__doc__)
        raise SystemExit(0)
    report = run(Path(__file__).resolve().parents[2])
    for case in report['cases']:
        if not case['correct']:
            print(json.dumps(case, ensure_ascii=False))
    print(f"signed quotes self-test: {report['correct']} / {report['total']} passed")
    raise SystemExit(report['correct'] != report['total'])
