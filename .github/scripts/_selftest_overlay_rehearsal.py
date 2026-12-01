"""Run safe_merge.overlay_check with real local git and real failing children."""
from pathlib import Path
import hashlib
import importlib.util
import json
import subprocess
import sys
import tempfile
from unittest.mock import patch


def run(repo):
    repo = Path(repo).resolve()
    module_path = repo / '.github/scripts/safe_merge.py'
    spec = importlib.util.spec_from_file_location('overlay_consumer', module_path)
    consumer = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(consumer)
    ok = 'print("OK: synthetic rehearsal completed")\n'
    error = 'import sys\nprint("ERROR: synthetic known failure")\nsys.exit(1)\n'
    extra = error.replace('sys.exit(1)', 'print("ERROR: synthetic added failure")\nsys.exit(1)')
    crash = 'raise RuntimeError("synthetic rehearsal crashed")\n'
    signal = 'import os, signal\nos.kill(os.getpid(), signal.SIGTERM)\n'
    partial = error.replace('sys.exit(1)', 'raise RuntimeError("after diagnostic")')
    cases = [
        ('success', ok, ok, True),
        ('known same failure', error, error, True),
        ('known subset of base failures', extra, error, True),
        ('new failure against success', ok, error, False),
        ('new failure against different base failure', error, extra, False),
        ('traceback against success', ok, crash, False),
        ('traceback against known base failure', error, crash, False),
        ('same traceback in both', crash, crash, False),
        ('silent exit one', error, 'raise SystemExit(1)\n', False),
        ('silent exit two', ok, 'raise SystemExit(2)\n', False),
        ('signal termination', error, signal, False),
        ('known diagnostic with exit two', error, error.replace('exit(1)', 'exit(2)'), False),
        ('known diagnostic then traceback', error, partial, False),
        ('base traceback after same diagnostic', partial, error, False),
        ('base exit two after same diagnostic', error.replace('exit(1)', 'exit(2)'), error, False),
    ]
    results = []
    for name, base_script, head_script, expected in cases:
        with tempfile.TemporaryDirectory(prefix='acd-overlay-probe-') as directory:
            root = Path(directory) / 'repository'
            scripts = root / '.github/scripts'
            scripts.mkdir(parents=True)
            (root / 'LICENSES').mkdir()
            (scripts / 'check_repository_consistency.py').write_text('print("synthetic consistency passed")\n')
            rehearsal = scripts / 'rehearse_version_freeze.py'
            rehearsal.write_text(base_script)
            marker = root / 'LICENSES/fixture.md'
            marker.write_text('synthetic base\n')

            def git(*args):
                return subprocess.check_output(['git', *args], cwd=root, stderr=subprocess.STDOUT, text=True).strip()

            git('init', '-q')
            git('config', 'user.name', 'Synthetic fixture')
            git('config', 'user.email', 'fixture@example.invalid')
            git('add', '.')
            git('commit', '-qm', 'synthetic base')
            base = git('rev-parse', 'HEAD')
            rehearsal.write_text(head_script)
            marker.write_text('synthetic proposal\n')
            git('add', '.')
            git('commit', '-qm', 'synthetic proposal')
            head = git('rev-parse', 'HEAD')
            before = {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest()
                      for p in (rehearsal, marker, scripts / 'check_repository_consistency.py')}
            real_run = consumer.run
            commands = []

            def local_run(cmd, cwd=None, check=True):
                commands.append(cmd)
                assert cmd[0] != 'gh' and not (cmd[0] == 'git' and cmd[1] in ('push', 'fetch'))
                return real_run(cmd, cwd=root if cwd is None else cwd, check=check)

            with patch.object(consumer, 'run', local_run):
                actual, diagnostic = consumer.overlay_check('synthetic', head, base)
            after = {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest()
                     for p in (rehearsal, marker, scripts / 'check_repository_consistency.py')}
            worktrees = git('worktree', 'list', '--porcelain')
            preserved = before == after and git('rev-parse', 'HEAD') == head and worktrees.count('worktree ') == 1
            results.append({'case': name, 'expected': expected, 'actual': actual,
                            'correct': actual == expected and preserved, 'diagnostic': diagnostic,
                            'source_and_head_unchanged': preserved,
                            'commands': len(commands)})
    return {'correct': sum(r['correct'] for r in results), 'total': len(results), 'cases': results}


if __name__ == '__main__':
    if sys.argv[1:] not in ([], ['--help'], ['-h']):
        raise SystemExit('usage: _selftest_overlay_rehearsal.py')
    if sys.argv[1:]:
        print(__doc__)
        raise SystemExit(0)
    report = run(Path(__file__).resolve().parents[2])
    for case in report['cases']:
        if not case['correct']:
            print(json.dumps(case, ensure_ascii=False))
    print(f"overlay rehearsal self-test: {report['correct']} / {report['total']} passed")
    raise SystemExit(report['correct'] != report['total'])
