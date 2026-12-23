#!/usr/bin/env python3
"""草案 scanner の対象選択と空本文の扱いを、隔離した実 CLI で対照する。

実在の草案・台帳・固定結果は読まず、一時 LICENSES の合成本文だけを使う。
Check 489 から実行する。python3 .github/scripts/probe_draft_scanners.py
"""
from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def main() -> int:
    source = Path(__file__).resolve().parent
    sys.path.insert(0, str(source))
    from _lib_load_imports import load_time_closure
    roots = ('scan_draft_terms.py', 'scan_draft_ambiguity.py', 'moved_clauses.py', 'measure_clause_overlap.py')
    missing = [name for name in roots if not (source / name).is_file()]  # 閉包は在らない根を黙って落とすので、根はここで確かめる
    if missing:
        print(f"self-test: the scanners to copy are missing: {missing}")
        return 1
    valid = ('Synthetic fixture\n' + '-' * 80 + '\n1. TERMS\n'
             '  1.1  "Work" means this fixture.\n'
             '  1.2  The Dedicator may use the work under applicable law.\n'
             '       The Dedicator names the Work and its copy.\n'
             '       A wilful or willful act is a candidate.\nEND OF TERMS\n')
    zero = '1. TERMS\n  1.1  You may use.\nEND OF TERMS\n'
    pointer = ('ACD-1.9-DRAFT -- THIS DRAFT HAS BEEN FROZEN. THIS FILE IS A POINTER.\n'
               + 'Old explanatory notes. ' * 200)
    two = {'ACD-1.9-DRAFT.txt': valid + 'Old notes. ' * 100, 'ACD-1.10-DRAFT.txt': valid}
    # name, input files, explicit path(s) (None means default), selected filename, real candidate expected
    cases = [
        ('none', {}, None, None, False),
        ('only-pointer', {'ACD-1.9-DRAFT.txt': pointer}, None, None, False),
        ('empty', {'ACD-1.10-DRAFT.txt': ''}, None, None, False),
        ('whitespace', {'ACD-1.10-DRAFT.txt': ' \n\t\n'}, None, None, False),
        ('no-clauses', {'ACD-1.10-DRAFT.txt': '1. TERMS\nUnnumbered prose.\n'}, None, None, False),
        ('bad-utf8', {'ACD-1.10-DRAFT.txt': b'\xff'}, None, None, False),
        ('long-pointer', {'ACD-1.9-DRAFT.txt': pointer, 'ACD-1.10-DRAFT.txt': valid},
         None, 'ACD-1.10-DRAFT.txt', True),
        ('two-working', two, None, None, False),
        ('two-working-reversed-length', {'ACD-1.9-DRAFT.txt': valid,
                                       'ACD-1.10-DRAFT.txt': valid + 'New notes. ' * 200}, None, None, False),
        ('explicit-older', two, 'ACD-1.9-DRAFT.txt', 'ACD-1.9-DRAFT.txt', True),
        ('explicit-newer', two, 'ACD-1.10-DRAFT.txt', 'ACD-1.10-DRAFT.txt', True),
        ('explicit-two', two, ('ACD-1.9-DRAFT.txt', 'ACD-1.10-DRAFT.txt'), None, False),
        ('explicit-release', {'ACD-1.4.txt': valid}, 'ACD-1.4.txt', 'ACD-1.4.txt', True),
        ('explicit-missing', {'ACD-1.10-DRAFT.txt': valid}, 'missing.txt', None, False),
        ('explicit-empty', {'ACD-1.10-DRAFT.txt': valid, 'empty.txt': ''}, 'empty.txt', None, False),
        ('explicit-prose', {'prose.txt': 'Not a numbered licence.\n'}, 'prose.txt', None, False),
        ('explicit-bad-utf8', {'bad.txt': b'\xff'}, 'bad.txt', None, False),
        ('explicit-pointer', {'ACD-1.9-DRAFT.txt': pointer}, 'ACD-1.9-DRAFT.txt', None, False),
        ('valid-zero', {'ACD-1.10-DRAFT.txt': zero}, None, 'ACD-1.10-DRAFT.txt', False),
    ]
    modes = [('scan_draft_terms.py', [], '⚠ wilful'),
             ('scan_draft_ambiguity.py', [], '定義語 Work'),
             ('scan_draft_ambiguity.py', ['--law'], 'applicable law'),
             ('scan_draft_ambiguity.py', ['--split'], "'its'")]
    count, failures = 0, []
    for label, files, explicit, selected, has_candidate in cases:
        with tempfile.TemporaryDirectory(prefix='acd-scan-input-') as directory:
            root = Path(directory)
            scripts = root / '.github/scripts'
            scripts.mkdir(parents=True)
            lic = root / 'LICENSES'
            lic.mkdir()
            # Copy actual scanner/parser code, not substitute output or mocked candidate detection.
            # 写すのは 4 つの根と、それらが読み込みの時に import する局所の lib の閉包 (2026-12-23・機械層: scan_draft_ambiguity の
            #   型 (k) を _lib_ambiguity_types.py へ分けたとき、名の一覧が lib を持たず、一時の木で import に失敗した)
            for name in sorted(load_time_closure(roots, source)):
                shutil.copyfile(source / name, scripts / name)
            for name, content in files.items():
                (lic / name).write_bytes(content if isinstance(content, bytes) else content.encode('utf-8'))
            for name, flags, needle in modes:
                args = [sys.executable, str(scripts / name), *flags]
                if explicit is not None:
                    paths = [explicit] if isinstance(explicit, str) else explicit
                    args.extend(str(lic / path) for path in paths)
                result = subprocess.run(args, cwd=root, capture_output=True, text=True, timeout=10)
                count += 1
                if selected is None:
                    ok = (result.returncode != 0 and not result.stdout.strip()
                          and bool(result.stderr.strip()) and 'Traceback' not in result.stderr)
                else:
                    ok = result.returncode == 0 and result.stdout.startswith('# ' + selected + ': ')
                    if has_candidate:
                        ok = ok and needle in result.stdout
                    if label == 'valid-zero':
                        ok = ok and (('混在なし' in result.stdout) if name == 'scan_draft_terms.py'
                                     else not any(line.startswith('- ') for line in result.stdout.splitlines()))
                if not ok:
                    shown = result.stderr or result.stdout
                    # 子の Traceback は最後の行 (例外) だけを出す (2026-12-23): 丸ごと出すと、Check 489 の RED の文に
                    #   "Traceback (most recent call last)" が載り、mutation_probe が正しい RED を CRASHED と数えた
                    if 'Traceback (most recent call last)' in shown:
                        shown = 'Traceback … ' + shown.strip().splitlines()[-1]
                    failures.append(f'{label}/{name}/{flags}: rc={result.returncode}, '
                                    f'output={shown[:180]!r}')
    if failures:
        print('\n'.join(failures), file=sys.stderr)
        return 1
    print(f'self-test: {count} passed (isolated draft selection and input controls)')
    return 0


if __name__ == '__main__':
    if '-h' in sys.argv or '--help' in sys.argv:
        print(__doc__)
        sys.exit(0)
    sys.exit(main())
