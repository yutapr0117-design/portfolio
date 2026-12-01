#!/usr/bin/env python3
"""読み合わせ表が別の入力を上書きしないことを、一時資料の実入口で確認する。"""
from __future__ import annotations

import argparse
import contextlib
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile


def exercise(repo: Path) -> dict:
    script = repo / '.github/scripts/paraphrase_sheet.py'
    source_hash = hashlib.sha256(script.read_bytes()).hexdigest()
    results = []
    env = {**os.environ, 'PYTHONDONTWRITEBYTECODE': '1'}
    first = 'Section 4.1 grants permission.\n'
    second = 'Section 8.1 grants a patent licence.\n'

    with tempfile.TemporaryDirectory(prefix='acd-sheet-output-') as directory:
        root = Path(directory).resolve()  # macOS の /var → /private/var: main() が入力を resolve するので ROOT も実体の path に揃える

        def files(case: Path, names: list[str]) -> list[Path]:
            out = []
            for i, name in enumerate(names):
                p = case / name
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(first if i == 0 else second)
                out.append(p)
            return out

        def snapshot(path: Path) -> dict:
            return {str(p.relative_to(path)): hashlib.sha256(p.read_bytes()).hexdigest()
                    for p in path.rglob('*') if p.is_file()} if path.exists() else {}

        def cli(paths: list[Path], dest: Path | None):
            args = [sys.executable, str(script), '--version', '1.4']
            if dest is not None:
                args += ['--out', str(dest)]
            return subprocess.run([*args, *map(str, paths)], cwd=root, env=env, capture_output=True, text=True)

        for i, names in enumerate([
                ['a/b.md', 'a__b.md'], ['a__b.md', 'a/b.md'],
                ['unique.md', 'a/b.md', 'a__b.md'],
                ['a/b/c.md', 'a__b/c.md'], ['章/説明.md', '章__説明.md']]):
            case = root / f'collision-{i}'
            inputs = files(case, names)
            for existing in (False, True):
                dest = case / ('existing' if existing else 'missing')
                if existing:
                    dest.mkdir()
                    (dest / 'keep.sheet.md').write_text('prior completed material\n')
                before_input = {p: p.read_bytes() for p in inputs}
                before_output = snapshot(dest)
                r = cli(inputs, dest)
                stable = all(p.read_bytes() == b for p, b in before_input.items())
                correct = (r.returncode == 2 and not r.stdout and 'sheet output collision' in r.stderr
                           and snapshot(dest) == before_output and dest.exists() == existing and stable)
                results.append(dict(case=f'collision {i}, existing={existing}', correct=correct,
                                    rc=r.returncode, sources_unchanged=stable, sheet_count=len(list(dest.glob('*.sheet.md')))))

        case = root / 'repeat'
        one = files(case, ['one.md'])[0]
        for label, duplicate in [('same input twice', one), ('symlink alias', case / 'alias.md')]:
            if duplicate != one:
                duplicate.symlink_to(one)
            dest = case / label.replace(' ', '-')
            r = cli([one, duplicate], dest)
            results.append(dict(case=label, correct=r.returncode == 2 and not dest.exists()
                                and not r.stdout and 'sheet output collision' in r.stderr, rc=r.returncode))

        inputs = files(root / 'count-only', ['a/b.md', 'a__b.md'])
        r = cli(inputs, None)
        results.append(dict(case='count-only needs no filenames', correct=r.returncode == 0 and '合計 2 文（2 冊' in r.stdout))
        for i, names in enumerate([['one.md', 'two.md'], ['a/answer.md', 'b/answer.md']]):
            inputs = files(root / f'normal-{i}', names)
            dest = inputs[0].parent.parent / f'normal-output-{i}'
            before = {p: p.read_bytes() for p in inputs}
            r = cli(inputs, dest)
            sheets = list(dest.glob('*.sheet.md'))
            correct = (r.returncode == 0 and len(sheets) == 2
                       and any(first.strip() in p.read_text() for p in sheets)
                       and any(second.strip() in p.read_text() for p in sheets)
                       and all(p.read_bytes() == b for p, b in before.items()))
            results.append(dict(case=f'normal distinct {i}', correct=correct))
            previous = snapshot(dest)
            r = cli(inputs, dest)
            results.append(dict(case=f'normal repeat {i}', correct=r.returncode == 0 and snapshot(dest) == previous))
            inputs[0].write_text('No clause is named in this source.\n')
            r = cli(inputs, dest)
            texts = [p.read_text() for p in sheets]
            results.append(dict(case=f'normal becomes zero references {i}', correct=r.returncode == 0
                                and not any(first.strip() in t for t in texts)
                                and any('条を名指す文 **0**' in t for t in texts)))

        # 同じCLI入口を一時ROOTで呼び、repo相対の先頭点の変換を検査する。
        sys.path.insert(0, str(repo / '.github/scripts'))
        spec = importlib.util.spec_from_file_location('sheet_output_consumer', script)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        case = root / 'leading-dot'
        inputs = files(case, ['.answer.md', '_answer.md'])
        module.ROOT = case
        dest = case / 'out'
        stdout, stderr = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            rc = module.main(['--version', '1.4', '--out', str(dest), *map(str, inputs)])
        results.append(dict(case='leading dot vs underscore', correct=rc == 2 and not dest.exists()
                            and not stdout.getvalue() and 'sheet output collision' in stderr.getvalue(), rc=rc))

    stable = hashlib.sha256(script.read_bytes()).hexdigest() == source_hash
    return dict(total=len(results), passed=sum(r['correct'] for r in results), results=results,
                consumer_sha256=source_hash, original_consumer_unchanged=stable,
                scope='Temporary source docs and actual paraphrase_sheet CLI/main; existing frozen ACD-1.4 read only.')


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument('repo', nargs='?', type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument('--json', action='store_true')
    args = parser.parse_args()
    result = exercise(args.repo.resolve())
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"sheet output self-test: {result['passed']} / {result['total']} passed")
        for row in result['results']:
            if not row['correct']:
                print(json.dumps(row, ensure_ascii=False))
    return int(result['passed'] != result['total'] or not result['original_consumer_unchanged'])


if __name__ == '__main__':
    raise SystemExit(main())
