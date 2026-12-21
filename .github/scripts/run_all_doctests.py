#!/usr/bin/env python3
"""`.github/scripts/` の doctest を全部回す (Check 512 の本体・2026-12-21・機械層 b4c023)。

なぜ在るか: doctest は「その関数がどう読むか」の唯一の仕様であることが多い (型 (u) の判定・census の行の割り方・robots の読み方)。
ところが doctest は、どこかが `doctest.testmod(<module>)` を呼ぶか、Check 489 の表がその道具の self-test を回すときにだけ走る。
2026-12-21 に数えると、doctest を持つ 70 本 (1,130 例) のうち 7 本・約 135 例 —— `scan_draft_ambiguity.py` の 91 例 (Check 468ab の
型 (r)・(s)・(u) の判定の例を含む)・`_lib_census_rows.py`・`count_b_topics.py`・`_lib_robots.py`・`checks_license_submission.py`・
`_lib_draft_advisory_checks.py`・`_lib_mutation_premise.py` —— は CI のどこでも回っていなかった。壊れても緑のまま main に入る。

やること: `.github/scripts/*.py` のうち `>>> ` で始まる行を持つ file を全部拾い (名の一覧を持たない —— 新しい道具も自動で入る)、
import して `doctest.testmod` を回す。1 つの process で 70 本が 0.3 秒 (2026-12-21・M3 Max)。import の失敗も失敗に数える。
`>>> ` の行を持つのに例を 1 つも集めない module (docstring の外の文字列に `>>> ` を書いた形) は「集めない」として名指す。

出力の最後の行: `doctest-all: M modules / N examples / F failed / Z collected-none`。

    python3 .github/scripts/run_all_doctests.py               # 全部
    python3 .github/scripts/run_all_doctests.py --self-test   # 作り物の module で、失敗と集めないを見つけることを当てる

限り (逆側): doctest が在るかは見ない (doctest の無い道具は数に入らない)。doctest が正しい仕様かも見ない。import するので、
`if __name__ == "__main__":` の外で仕事をする道具は import の時に動く —— Check 512 は別の process で回す。
"""
from __future__ import annotations

import contextlib
import doctest
import importlib
import io
import re
import sys
import tempfile
from pathlib import Path

_DOCTEST_LINE = re.compile(r"^\s*>>> ", re.M)


def doctest_files(scripts: Path) -> list[Path]:
    """`>>> ` の行を持つ `*.py` を名の順に返す (自分も含む)。"""
    return sorted(p for p in scripts.glob("*.py") if _DOCTEST_LINE.search(p.read_text(encoding="utf-8", errors="replace")))


def run(scripts: Path) -> tuple[int, int, list[str], list[str]]:
    """(module 数, 例の数, 失敗の名指し, 集めない module) を返す。stdout と stderr は飲み込む (例の中の print は doctest が見る)。"""
    files = doctest_files(scripts)
    sys.path.insert(0, str(scripts))
    examples, failed, none = 0, [], []
    sink = io.StringIO()
    # 循環 import の組 (本体と、本体からだけ使う lib —— find_stale_absence と _lib_stale_absence_evidence・2026-12-21) は、lib を先に
    #   import すると「partially initialized」で落ちる。名の順の 1 巡目で ImportError になった module は後回しにし、2 巡目で回す
    #   (本体の import が lib を sys.modules に入れている)。2 巡目でも落ちれば失敗に数える
    deferred: list[Path] = []
    for rnd, todo in ((1, files), (2, deferred)):
        for p in list(todo):
            try:
                with contextlib.redirect_stderr(sink), contextlib.redirect_stdout(sink):
                    mod = sys.modules.get(p.stem) or importlib.import_module(p.stem)
                    res = doctest.testmod(mod, report=True)
            except ImportError as exc:
                if rnd == 1:
                    deferred.append(p)
                    continue
                failed.append(f"{p.name}: import の失敗 (2 巡目も) {type(exc).__name__}: {str(exc)[:120]}")
                continue
            except BaseException as exc:  # SystemExit を含む: import の時に動いて止まる道具も失敗に数える
                failed.append(f"{p.name}: import / 実行の失敗 {type(exc).__name__}: {str(exc)[:120]}")
                continue
            examples += res.attempted
            if res.failed:
                failed.append(f"{p.name}: {res.failed} / {res.attempted} 例が失敗")
            if res.attempted == 0:
                none.append(p.name)
    return len(files), examples, failed, none


def self_test() -> list[str]:
    """作り物の module (通る・落ちる・docstring の外にだけ `>>> `・`>>> ` なし・循環 import の組) で、数と名指しを当てる。誤りの一覧を返す。"""
    errs = []
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        (root / "zz_ok_512.py").write_text('def f():\n    """\n    >>> 1 + 1\n    2\n    """\n', encoding="utf-8")
        (root / "zz_bad_512.py").write_text('def f():\n    """\n    >>> 1 + 1\n    3\n    """\n', encoding="utf-8")
        (root / "zz_none_512.py").write_text('X = """\n>>> 1\n"""\n', encoding="utf-8")
        (root / "zz_plain_512.py").write_text("Y = 1\n", encoding="utf-8")
        # 循環の組: lib (名の順で先) は本体を import し、本体は lib の名を import する (find_stale_absence の形)
        (root / "_lib_zz_cyc_512.py").write_text('import zz_cyc_512\nNOTE = 1\ndef g():\n    """\n    >>> 2 * 2\n    4\n    """\n',
                                                encoding="utf-8")
        (root / "zz_cyc_512.py").write_text('from _lib_zz_cyc_512 import NOTE\ndef h():\n    """\n    >>> NOTE\n    1\n    """\n',
                                           encoding="utf-8")
        n, ex, failed, none = run(root)
        for m in ("zz_ok_512", "zz_bad_512", "zz_none_512", "_lib_zz_cyc_512", "zz_cyc_512"):
            sys.modules.pop(m, None)
        sys.path.remove(str(root))
    if n != 5:
        errs.append(f"拾った module が {n} (期待 5 —— `>>> ` の無い file を拾った / 拾い漏れ)")
    if ex != 4:
        errs.append(f"例の数が {ex} (期待 4 —— 循環の組の lib を 2 巡目で回していない?)")
    if [f.split(":")[0] for f in failed] != ["zz_bad_512.py"]:
        errs.append(f"失敗の名指しが {failed} (期待 zz_bad_512.py だけ)")
    if none != ["zz_none_512.py"]:
        errs.append(f"集めない module が {none} (期待 zz_none_512.py)")
    return errs


def main(argv: list[str]) -> int:
    if argv and argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if argv and argv[0] == "--self-test":
        errs = self_test()
        for e in errs:
            print(f"FAIL: {e}")
        print(f"doctest-all self-test: {4 - len(errs)} / 4 passed")
        return 1 if errs else 0
    n, ex, failed, none = run(Path(__file__).resolve().parent)
    for f in failed:
        print(f"FAIL: {f}")
    for m in none:
        print(f"NONE: {m} は `>>> ` の行を持つのに doctest が例を集めない (docstring の外の文字列?)")
    print(f"doctest-all: {n} modules / {ex} examples / {len(failed)} failed / {len(none)} collected-none")
    return 1 if failed or none or n == 0 else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
