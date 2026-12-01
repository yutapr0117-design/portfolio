"""Keep existing private-phrase hash keys using synthetic text only."""
from pathlib import Path
import hashlib
import importlib.util
import json
import os
import subprocess
import sys
import tempfile

# Derived with the pre-sign-change producer from these public synthetic fixtures.
VOTE = 'The panel recorded -2 votes for this proposal'
VOTE_KEYS = {'87bf2f0c49d7'}
ORDINARY_KEYS = {'a535355a45f3'}
VERSION_KEYS = {'57302bf4d309', '72e82535925b', '8133525b2e05', 'd828972695a8', 'e3c92a674372'}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(repo):
    repo = Path(repo).resolve()
    scripts = repo / '.github/scripts'
    sys.path.insert(0, str(scripts))
    spec = importlib.util.spec_from_file_location('private_hash_compat_consumer', scripts / 'build_private_phrase_hashes.py')
    consumer = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(consumer)
    actual_manifest = scripts / 'private_phrase_hashes.txt'
    manifest_sha = sha(actual_manifest)
    cases = [
        ('negative numeric sign', VOTE, VOTE_KEYS, 'probe.md', 1),
        ('positive numeric sign', VOTE.replace('-2', '+2'), VOTE_KEYS, 'probe.md', 1),
        ('Unicode numeric sign', VOTE.replace('-2', '−2'), VOTE_KEYS, 'probe.md', 1),
        ('line folding', VOTE.replace('votes for', 'votes\nfor'), VOTE_KEYS, 'probe.md', 1),
        ('inserted link', VOTE.replace('recorded', 'recorded <https://example.invalid/>'), VOTE_KEYS, 'probe.md', 1),
        ('legacy soft break', VOTE.replace('recorded', 'recor=\nded'), VOTE_KEYS, 'probe.md', 1),
        ('legacy hex-looking text', VOTE.replace('recorded', 'recorded =41'), VOTE_KEYS, 'probe.md', 1),
        ('unsigned historical equivalent', VOTE.replace('-2', '2'), VOTE_KEYS, 'probe.md', 1),
        ('ordinary words', VOTE.replace('-2', 'two'), ORDINARY_KEYS, 'probe.md', 1),
        ('ordinary versions and dates', 'The ACD-1.4 clause was dated 2026-11-23 in draft', VERSION_KEYS, 'probe.md', 5),
        ('different numeric value remains unmatched', VOTE.replace('-2', '-3'), VOTE_KEYS, 'probe.md', 0),
        ('fewer than eight words remains unmatched', 'The panel recorded -2 votes for this', VOTE_KEYS, 'probe.md', 0),
        ('public rounds remain outside the tree scan', VOTE, VOTE_KEYS, 'LICENSES/rounds/public.txt', 0),
        ('offlist-named fixture remains in the tree scan', VOTE, VOTE_KEYS, 'LICENSES/rounds/test-offlist.txt', 1),
    ]
    results = []
    for label, text, stored_keys, relative, expected in cases:
        with tempfile.TemporaryDirectory(prefix='acd-private-hash-') as directory:
            root = Path(directory)
            target = root / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text)
            manifest = root / consumer.HASHES
            manifest.parent.mkdir(parents=True, exist_ok=True)
            manifest.write_text('# Synthetic fixture only\n' + ' '.join(sorted(stored_keys)) + '\n')
            subprocess.run(['git', 'init', '-q'], cwd=root, check=True, capture_output=True)
            subprocess.run(['git', 'add', '--', relative, consumer.HASHES], cwd=root, check=True, capture_output=True)
            before = {relative: sha(target), consumer.HASHES: sha(manifest), '.git/index': sha(root / '.git/index')}
            found = consumer.tree_hits(root, consumer.read_hashes(root))
            want = {relative: expected} if expected else {}
            after = {relative: sha(target), consumer.HASHES: sha(manifest), '.git/index': sha(root / '.git/index')}
            results.append({'case': label, 'correct': found == want and before == after,
                            'expected_hits': want, 'actual_hits': found, 'input_and_index_unchanged': before == after})
    for label, existing, public_location, expected in [
        ('CLI writes the existing hash format', set(), None, VOTE_KEYS),
        ('CLI keeps a synthetic legacy manifest without a second key', VOTE_KEYS, None, VOTE_KEYS),
        ('CLI excludes a phrase already in the tracked tree', set(), 'tree', set()),
        ('CLI excludes a phrase in public source material', set(), 'rounds', set()),
    ]:
        with tempfile.TemporaryDirectory(prefix='acd-private-builder-') as directory:
            temporary = Path(directory)
            root = temporary / 'repository'
            script_dir = root / '.github/scripts'
            script_dir.mkdir(parents=True)
            for name in ('build_private_phrase_hashes.py', 'verify_dossier_quotations.py'):
                (script_dir / name).write_bytes((scripts / name).read_bytes())
            manifest = root / consumer.HASHES
            manifest.write_text('# Synthetic fixture only\n' + ' '.join(sorted(existing)) + '\n')
            (root / 'README.md').write_text(VOTE if public_location == 'tree' else '# Temporary test repository\n')
            if public_location == 'rounds':
                source = root / 'LICENSES/rounds/public.txt'
                source.parent.mkdir(parents=True)
                source.write_text(VOTE)
            subprocess.run(['git', 'init', '-q'], cwd=root, check=True, capture_output=True)
            tracked = ['README.md', '.github/scripts/build_private_phrase_hashes.py',
                       '.github/scripts/verify_dossier_quotations.py', consumer.HASHES]
            if public_location == 'rounds':
                tracked.append('LICENSES/rounds/public.txt')
            subprocess.run(['git', 'add', '--', *tracked], cwd=root, check=True, capture_output=True)
            input_file = temporary / 'synthetic-input.txt'
            input_file.write_text(VOTE)
            cache = temporary / 'empty-cache'
            cache.mkdir()
            def snapshot():
                return {str(p.relative_to(temporary)): sha(p) for p in temporary.rglob('*')
                        if p.is_file() and p != manifest}
            before = snapshot()
            env = {**os.environ, 'PYTHONDONTWRITEBYTECODE': '1', 'PYTHONPATH': str(scripts),
                   'DOSSIER_ARCHIVE_CACHE': str(cache), 'DOSSIER_EXTRA_SOURCES': ''}
            proc = subprocess.run([sys.executable, str(script_dir / 'build_private_phrase_hashes.py'), str(input_file)],
                                  cwd=root, env=env, capture_output=True, text=True, timeout=30)
            actual = consumer.read_hashes(root)
            unchanged = before == snapshot()
            results.append({'case': label, 'correct': proc.returncode == 0 and not proc.stderr and actual == expected and unchanged,
                            'expected_keys': sorted(expected), 'actual_keys': sorted(actual),
                            'other_inputs_and_index_unchanged': unchanged, 'returncode': proc.returncode,
                            'stdout': proc.stdout, 'stderr': proc.stderr})
    assert sha(actual_manifest) == manifest_sha
    return {'correct': sum(r['correct'] for r in results), 'total': len(results),
            'consumer_sha256': sha(scripts / 'build_private_phrase_hashes.py'),
            'actual_manifest_sha256': manifest_sha, 'actual_manifest_unchanged': True,
            'scope': 'All phrase inputs and legacy keys are synthetic; no real private correspondence was read or reconstructed.',
            'cases': results}


if __name__ == '__main__':
    if sys.argv[1:] not in ([], ['--help'], ['-h']):
        raise SystemExit('usage: _selftest_private_hash_compat.py')
    if sys.argv[1:]:
        print(__doc__)
        raise SystemExit(0)
    report = run(Path(__file__).resolve().parents[2])
    for case in report['cases']:
        if not case['correct']:
            print(json.dumps(case, ensure_ascii=False))
    print(f"private hash compatibility self-test: {report['correct']} / {report['total']} passed")
    raise SystemExit(report['correct'] != report['total'])
