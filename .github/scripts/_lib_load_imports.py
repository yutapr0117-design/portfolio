"""一時の木へ module を写して回す自己検査のための、「読み込みの時に走る局所 import」の閉包。

`_selftest_topic_wrapping.py`・`_selftest_round_boundary.py`・`moved_clauses.py` の自己検査は、道具と helper を名の一覧で
一時の dir へ写して回す。2026-12-22 に census のヘッダと本文の切り出しを新しい `_lib_census_mail.py` へ移した PR（#11226）で、
2 つの自己検査の一覧にその名が無く、一時の木で census が import に失敗した —— 出力の file が無いという FileNotFoundError で
出たので、原因が見えにくかった（CI の Check 489）。一覧を手で直す代わりに、写す根から閉包を数える。

拾うのは module の読み込みの時に走る `import x` と `from x import y`（`if`・`try`・`with`・class の本体の中のものと、
`__main__` の分岐の中のものも —— 写した道具は script として回る）で、同じ dir に `x.py` が在るものだけ。関数の中の import は
拾わない —— それは関数を呼ぶ時にだけ走り、多めに拾う `_lib_defer489.import_closure` は census と add_round の根から 278 本を
返した（写す一覧には広すぎる）。関数の中で import する lib は、各自己検査が名で挙げ続ける。
"""
from __future__ import annotations

import ast
from pathlib import Path

__all__ = ["load_time_closure"]


def _load_time_nodes(body: list[ast.stmt]):
    for node in body:
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            yield node
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)):
            continue
        else:
            for field in ("body", "orelse", "finalbody"):
                inner = getattr(node, field, None)
                if isinstance(inner, list):
                    yield from _load_time_nodes(inner)
            for handler in getattr(node, "handlers", None) or []:
                yield from _load_time_nodes(handler.body)


def load_time_closure(names, scripts: Path) -> set[str]:
    r"""`names`（`scripts` の中の file 名）から、読み込みの時に走る局所 import を推移的にたどった file 名の集合（根を含む）。

    在らない根は落とす（写す側が別に挙げた名を自分で確かめる）。

    >>> import tempfile
    >>> d = Path(tempfile.mkdtemp())
    >>> _ = (d / "tool.py").write_text("import json\nfrom _a import x\ntry:\n    import _b\nexcept ImportError:\n    _b = None\n"
    ...                                "def f():\n    import _late\nif __name__ == '__main__':\n    import _main_only\n")
    >>> _ = (d / "_a.py").write_text("from _c import y\nclass K:\n    import _d\n    def m(self):\n        import _late2\n")
    >>> for n in ("_b", "_c", "_d", "_late", "_late2", "_main_only"):
    ...     _ = (d / f"{n}.py").write_text("")
    >>> sorted(load_time_closure({"tool.py"}, d))
    ['_a.py', '_b.py', '_c.py', '_d.py', '_main_only.py', 'tool.py']
    >>> _ = (d / "_c.py").write_text("import _a\n")
    >>> sorted(load_time_closure(["_c.py", "missing.py"], d))
    ['_a.py', '_c.py', '_d.py']
    """
    seen: set[str] = set()
    todo = [n for n in names if (scripts / n).is_file()]
    while todo:
        name = todo.pop()
        if name in seen:
            continue
        seen.add(name)
        try:
            tree = ast.parse((scripts / name).read_text(encoding="utf-8"))
        except (OSError, SyntaxError, ValueError):
            continue
        for node in _load_time_nodes(tree.body):
            mods = ([a.name for a in node.names] if isinstance(node, ast.Import)
                    else [node.module] if node.module and node.level == 0 else [])
            for mod in mods:
                target = mod.split(".")[0] + ".py"
                if (scripts / target).is_file():
                    todo.append(target)
    return seen
