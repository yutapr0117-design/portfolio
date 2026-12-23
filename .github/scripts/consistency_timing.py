#!/usr/bin/env python3
"""consistency_timing.py — CHECK_TIMING=1 のとき、consistency の各 checks_* module の run の所要を測り、終わりに上位を 1 行で出す。

AI-generated implementation (機械層 b4c023・2026-12-23)。

**なぜ在るか**: CI の consistency の step は 84〜122 秒（2026-12-23 の main の run 9 本）で、PR ごとの待ちの大半を占める。
そのうち Check 489 の道具の行（4 並列）が 36〜60 秒と log に出るが、残りの約 50 秒がどの module で使われているかは
どこにも出ない。489 の重い行を 2 本速くした（#12097・#12365）が、効きは CPU で約 10 秒・4 並列の壁時計で数秒で、
runner の揺れ（同じ木で 36〜60 秒）に埋もれて測れなかった。次に削る所を、推測でなく CI の log の数で選ぶための道具。

**働き**: 環境変数 `CHECK_TIMING` が "1" のときだけ、import される checks_* module の `run` を時間を測る関数で包み、
終了時に「consistency の時間 (CHECK_TIMING): 計 N 秒・module の run の上位 K: 名 秒・…」を 1 行出す。
- 測るのは gate 本体からの呼び出し（ctx.ROOT がこの repo）だけ。Check 489 などの self-test が一時の木で他の module の
  run を呼ぶ分は数えない（数えると 489 の中の時間を 2 度数える）。
- 他の import hook（probe_scope の範囲の絞り）より前に置かれても、spec は残りの finder に任せてから loader を包むので、
  絞りの働きは変わらない。
- **環境変数が無ければ何もしない** —— ふだんの verify / mutation の probe / 道具の出力は変わらない（出力の行を数える道具を壊さない）。
- 読んだ変数は環境から消すので、consistency の中から子のプロセスで回る consistency や道具は測らず、出力も変わらない。
"""
from __future__ import annotations

import atexit
import importlib.abc
import os
from pathlib import Path
import sys
import time

_REPO = Path(__file__).resolve().parents[2]
# 読んだら環境から消す: consistency の中の道具 (Check 489 の行・確定の予行) が子のプロセスで consistency を回すと、受け継いだ
#   CHECK_TIMING で子も終わりに 1 行を足し、出力の終わりの行を読む道具を狂わせうる。測るのは CI の step の本体の 1 回だけ
_ON = os.environ.pop("CHECK_TIMING", None) == "1"
_START = time.perf_counter()
_SPENT: dict[str, float] = {}


def timed(name, orig, spent=None, repo=None):
    """run を包み、gate 本体からの呼び出し (ctx.ROOT が repo) の所要を spent[name] に足す。

    >>> import tempfile, types
    >>> book = {}
    >>> run = timed("checks_x", lambda ctx: "done", book, Path("/repo"))
    >>> run(types.SimpleNamespace(ROOT=Path("/repo"))), sorted(book)
    ('done', ['checks_x'])
    >>> with tempfile.TemporaryDirectory() as d:
    ...     _ = run(types.SimpleNamespace(ROOT=Path(d)))
    >>> run(types.SimpleNamespace()), len(book)  # 一時の木と ROOT の無い ctx は数えない
    ('done', 1)
    """
    spent = _SPENT if spent is None else spent
    repo = _REPO if repo is None else repo

    def run(ctx):
        root = getattr(ctx, "ROOT", None)
        if root is None or Path(root).resolve() != repo:
            return orig(ctx)
        t0 = time.perf_counter()
        try:
            return orig(ctx)
        finally:
            spent[name] = spent.get(name, 0.0) + time.perf_counter() - t0
    return run


def summary(spent, total, top=12):
    """終わりに出す 1 行。秒は小数 1 桁、上位は所要の大きい順。

    >>> summary({"checks_a": 1.04, "checks_b": 30.0, "checks_c": 2.5}, 40.0, top=2)
    'consistency の時間 (CHECK_TIMING): 計 40.0 秒・module の run の計 33.5 秒・上位 2: checks_b 30.0・checks_c 2.5'
    >>> summary({}, 3.0)
    'consistency の時間 (CHECK_TIMING): 計 3.0 秒・module の run の計 0.0 秒・上位 0: (測った run が無い)'
    """
    ranked = sorted(spent.items(), key=lambda kv: -kv[1])[:top]
    body = "・".join(f"{k} {v:.1f}" for k, v in ranked) or "(測った run が無い)"
    return (f"consistency の時間 (CHECK_TIMING): 計 {total:.1f} 秒・module の run の計 {sum(spent.values()):.1f} 秒"
            f"・上位 {len(ranked)}: {body}")


class _TimingFinder(importlib.abc.MetaPathFinder):
    def find_spec(self, name, path, target=None):
        if not name.startswith("checks_"):
            return None
        # 自分の型を除いた残りの finder に spec を任せる (probe_scope の絞りの loader もそのまま包む)。型で除くのは、2 つ目の
        #   _TimingFinder (CHECK_TIMING=1 の下の --self-test が足す) と互いに呼び合って再帰しないため (2026-12-23 に Check 489 で踏んだ)
        for finder in sys.meta_path:
            if isinstance(finder, _TimingFinder) or not hasattr(finder, "find_spec"):
                continue
            spec = finder.find_spec(name, path, target)
            if spec is not None:
                break
        else:
            return None
        if spec.loader is None:
            return spec
        inner = spec.loader

        class _Loader(importlib.abc.Loader):
            def create_module(self, s):
                return inner.create_module(s)

            def exec_module(self, module):
                inner.exec_module(module)
                if callable(getattr(module, "run", None)):
                    module.run = timed(name, module.run)

        spec.loader = _Loader()
        return spec


if _ON and not any(isinstance(f, _TimingFinder) for f in sys.meta_path):
    sys.meta_path.insert(0, _TimingFinder())
    atexit.register(lambda: print(summary(_SPENT, time.perf_counter() - _START), flush=True))


def self_test() -> list[str]:
    """doctest と、一時の dir の checks_* module を実際に import して run が包まれ、gate 本体の呼び出しだけ数えることを見る。"""
    import doctest
    import importlib
    import tempfile
    import types
    bad = []
    result = doctest.testmod(sys.modules[__name__], verbose=False)
    if result.failed or result.attempted < 7:
        bad.append(f"doctest {result.failed} failed / {result.attempted} attempted")
    name = "checks_timing_selftest_fake"
    finder = _TimingFinder()
    with tempfile.TemporaryDirectory() as d:
        Path(d, name + ".py").write_text("def run(ctx):\n    return 'ran'\n", encoding="utf-8")
        sys.path.insert(0, d)
        sys.meta_path.insert(0, finder)
        try:
            module = importlib.import_module(name)
            got = (module.run(types.SimpleNamespace(ROOT=_REPO)), module.run(types.SimpleNamespace(ROOT=Path(d))))
            if got != ("ran", "ran") or name not in _SPENT:
                bad.append(f"包んだ run が gate 本体の呼び出しを数えない: {got} / {sorted(_SPENT)}")
        finally:
            sys.meta_path.remove(finder)
            sys.path.remove(d)
            sys.modules.pop(name, None)
            _SPENT.pop(name, None)
    return bad


if __name__ == "__main__":
    if any(a in ("-h", "--help") for a in sys.argv[1:]):
        print(__doc__)
        sys.exit(0)
    if sys.argv[1:] == ["--self-test"]:
        errors = self_test()
        print(f"consistency-timing self-test: {2 - min(len(errors), 2)} passed / {len(errors)} failed")
        for e in errors:
            print("  -", e)
        sys.exit(1 if errors else 0)
    print(__doc__.strip().splitlines()[0])
    print("使い方: CHECK_TIMING=1 python3 .github/scripts/check_repository_consistency.py / python3 consistency_timing.py --self-test")
