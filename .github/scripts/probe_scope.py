"""probe_scope.py — mutation-probe が consistency gate を「名指した Check の module だけ」で走らせるための import hook。

**なぜ在るか (2026-11-04)**: probe は mutation 1 件ごとに gate 全体 (約 60 module) を走らせていた。
実 CI で 1 件 10.3 秒・shard あたり 25.7 分となり、timeout 30 分に対する余裕が 1.17 倍まで縮んだ。
mutation-probe.yml のコメントは 2026-09-29 に「余裕が 1.5 倍を切ったら、分割ではなく gate 全体を
走らせる構造を見直す」と記録していた (1 件あたりの所要は Check が増えるたびに伸び、分割では止まらない)。
2026-09-29 からの帰属は「名指した Check が発火したか」で決まるので、まず名指した Check の module
だけで走らせ、発火しなかったときだけ gate 全体で走らせ直す (mutation_probe.py)。判定は従来と同じになる。

**働き**: 環境変数 `CHECK_ONLY_MODULE` があるときだけ、それ以外の `checks_*` module の `run` を、gate 本体
(ctx.ROOT がこの repo) からの呼び出しでは何もしない関数へ差し替える (self-test が一時の木で回す実 Check は動く・scoped_out)。module 自体は import されるので、他 module が使う helper は残る。
値が `__monolith__` なら、すべての module の `run` を空にする (名指した Check が monolith 内にある場合)。
ただし `ALWAYS` の module (2026-12-23 から checks_self_integrity —— 本体に在った自己整合の 45 / 70 / 431) は常に走る。
**環境変数が無ければ何もしない** —— 通常の verify / CI の挙動は不変。
"""
import importlib.abc
import importlib.machinery
import os
from pathlib import Path
import re
import sys

_ONLY = os.environ.get("CHECK_ONLY_MODULE")


def scope_name():
    """全体検証と区別する出力名。環境は import 時に一度だけ読む。"""
    return _ONLY


def valid_scope(name):
    """存在しない module 名を全 split Check の省略として扱わない。

    >>> valid_scope('checks_tooling')
    True
    >>> valid_scope('__monolith__')
    True
    >>> all(valid_scope(p.stem) for p in Path(__file__).parent.glob('checks_*.py'))
    True
    >>> valid_scope('checks_this_module_does_not_exist')
    False
    >>> valid_scope('../checks_tooling')
    False
    """
    return name == "__monolith__" or bool(re.fullmatch(r"checks_[a-z0-9_]+", name) and Path(__file__).with_name(name + ".py").is_file())


_REPO = Path(__file__).resolve().parents[2]


def scoped_out(orig):
    """名指していない module の run を、gate 本体 (ctx.ROOT がこの repo) からの呼び出しでだけ空にする。

    **なぜ (2026-12-21・機械層)**: 以前は run を無条件に空にしていた。Check 489 は 476・470・473b の self-test を、一時の木に
    `run` を当てて回す (quotation_count_errors ほか 4 つ・67 例)。名指した module が checks_ci_verify の scoped の走りでは、その
    run が空で記録が 0 になり、489 は mutation に依らず必ず赤 —— 489 を名指す mutation は速い経路で何を壊しても「caught」に
    なっていた (空振り)。self-test は一時の木 (ROOT が repo の外) で呼ぶので、ROOT で gate 本体の呼び出しと分ける。

    >>> import tempfile, types
    >>> calls = []
    >>> run = scoped_out(lambda ctx: calls.append(ctx.ROOT))
    >>> run(types.SimpleNamespace(ROOT=_REPO)), calls
    (None, [])
    >>> with tempfile.TemporaryDirectory() as d:
    ...     _ = run(types.SimpleNamespace(ROOT=Path(d)))
    >>> len(calls)
    1
    >>> run(types.SimpleNamespace())  # ROOT の無い ctx は gate 本体と同じく空
    """
    def run(ctx):
        root = getattr(ctx, "ROOT", None)
        if root is None or Path(root).resolve() == _REPO:
            return None
        return orig(ctx)
    return run


# 範囲を絞っても必ず走らせる module (2026-12-23): 自己整合の 45 / 70 / 431 は本体に在った頃、どの CHECK_ONLY_MODULE でも
#   本体と一緒に走っていた。checks_self_integrity.py へ移した後も同じ被覆にする (静的な照合で軽い・帰属は名指しで決まるので変わらない)
ALWAYS = frozenset({"checks_self_integrity"})


def scoped_away(name, only):
    """範囲を絞ったときに run を空にする module か。

    >>> scoped_away('checks_tooling', 'checks_tooling'), scoped_away('checks_css', 'checks_tooling')
    (False, True)
    >>> scoped_away('checks_self_integrity', 'checks_tooling'), scoped_away('checks_self_integrity', '__monolith__')
    (False, False)
    >>> scoped_away('_lib_io', 'checks_tooling'), scoped_away('json', 'checks_tooling')
    (False, False)
    >>> all(Path(__file__).with_name(n + '.py').is_file() for n in ALWAYS)
    True
    """
    return name.startswith("checks_") and name != only and name not in ALWAYS


class _ScopedFinder(importlib.abc.MetaPathFinder):
    def find_spec(self, name, path, target=None):
        if not scoped_away(name, _ONLY):
            return None
        spec = importlib.machinery.PathFinder.find_spec(name, path)
        if spec is None or spec.loader is None:
            return spec
        _orig = spec.loader

        class _Loader(importlib.abc.Loader):
            def create_module(self, s):
                return _orig.create_module(s)

            def exec_module(self, module):
                _orig.exec_module(module)
                module.run = scoped_out(module.run)

        spec.loader = _Loader()
        return spec


if _ONLY:
    if not valid_scope(_ONLY):
        sys.exit(f"ERROR: unknown CHECK_ONLY_MODULE: {_ONLY!r}; no checks were run")
    sys.meta_path.insert(0, _ScopedFinder())
