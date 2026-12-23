#!/usr/bin/env python3
"""_lib_defer489.py — safe_merge が「手元の Check 489 の時間切れ」だけを、その PR の head の CI の 489 に委ねる口 (議題 133・2026-12-20)。

**なぜ**: 2026-12-20 に手元の Mac が、素の CPU でふつうの 7〜10 倍遅くなった (python の 3,000 万回の足し算が user 9.5 秒)。CI の 489 は
12-18〜20 で「170 本・4 並列・35〜47 秒」で伸びていなかったのに、手元の consistency は 489 の 60 秒の時間切れだけで赤になり、統合の列は
07:30 UTC から merge 0 になった。物差し (60 秒) は動かさず、時間切れの帰属を CI に委ねる。

**口の開け方** (条件 (d)): env `SAFE_MERGE_DEFER_489_TIMEOUT=1` のときだけ開く。既定は閉じる。統合は Mac が戻るまで開けて回し、
戻ったら外す (閉じる時は下の (j) の数で知らせる)。

**委ねる条件** (議題 133 の (a)〜(j)・5/0/0):
  (a) 手元の ERROR が Check 489 の 1 行だけで、その項が全部「<道具>: 60 秒で終わらない (1 本だけで回しても)」。他の失敗
      (道具が rc≠0 で落ちる・期待の出力が無い・構文) が 1 つでも在れば委ねない (今までどおり STOP)。
  (e) PR が 489 の表の道具の file かその import 先 (推移的・`import_closure`)、checks_ci_verify.py・_lib_ci_probe_table.py・_lib_ci_selftests.py を触れば
      委ねない (速さそのものを変えうる PR)。
  (g) CI は、head の SHA の Architecture pipeline の最新の run が success のときに限る (古い success へ遡らない・`pick_run`)。
  (h) その run の log の「OK: Check 489: 版確定日の道具 N 本」の N が、手元の重ねた木の tools489 の本数と同じこと。時間切れの道具の
      名が、手元の表に在ること。
  (c) 60 秒は動かさない (この module は時間切れを数えない —— 489 の出力を読むだけ)。
**記録** (条件 (b)(i)): 委ねたら STOP ではなく「DEFERRED-489: …」の 1 行を出し、PR へのコメントに SHA・run id・時間切れの道具の名と
手元の秒を残す (merge の commit には書かない)。
**閉じる時の数** (条件 (f)(j)): main の最近の Architecture pipeline の run の 489 の秒 (と赤) を並べる。時間切れの道具 1 本を単独で
回した秒を出し、30 秒を下回ったら「口を閉じる時」と言う。

自己検査: `python3 .github/scripts/_lib_defer489.py --self-test` (doctest・Check 489 の表)。
"""
from __future__ import annotations

import ast
import json
import re
import subprocess
import sys
import time
from pathlib import Path

ENV = "SAFE_MERGE_DEFER_489_TIMEOUT"
WORKFLOW = "Architecture Constraint Validation Pipeline"
# _lib_ci_selftests.py は 2026-12-23 に checks_ci_verify.py から移した 489 の自己検査 6 本 (移す前は本体の中で守られていた)
GUARD_FILES = {".github/scripts/checks_ci_verify.py", ".github/scripts/_lib_ci_probe_table.py", ".github/scripts/_lib_ci_selftests.py"}
CLOSE_BELOW = 30  # (j) 時間切れの道具 1 本が単独でこの秒を下回ったら、口を閉じる時
_ERR = re.compile(r"ERROR: Check 489: 版確定日に手で回す道具が動かない \((\[.*\])\)。")
_ITEM = re.compile(r"^(?P<tool>[^:\s]+): 60 秒で終わらない \(1 本だけで回しても\)$")
_OK = re.compile(r"OK: Check 489: 版確定日の道具 (\d+) 本が今の tree で動き、scripts の構文も通る \((\d+) 並列・(\d+) 秒\)")


def timeout_tools(stdout: str) -> list[str] | None:
    """(a) 手元の consistency の出力の ERROR が、489 の時間切れの項だけなら道具の名を返す。他の ERROR・他の項が在れば None。

    >>> ok = "OK: Check 1\\nERROR: Check 489: 版確定日に手で回す道具が動かない (['a.py: 60 秒で終わらない (1 本だけで回しても)', " \\
    ...      "'b.py: 60 秒で終わらない (1 本だけで回しても)'])。確定手順 §0.13 が頼る道具なので、…\\n"
    >>> timeout_tools(ok)
    ['a.py', 'b.py']
    >>> timeout_tools(ok + "ERROR: Check 424: 表の行数\\n") is None
    True
    >>> timeout_tools(ok.replace("'b.py: 60 秒で終わらない (1 本だけで回しても)'", "'b.py: rc=1'")) is None
    True
    >>> timeout_tools("OK: all\\n") is None, timeout_tools("ERROR: Check 489: 版確定日に手で回す道具が動かない (壊れた)。\\n") is None
    (True, True)
    """
    errs = [ln for ln in stdout.splitlines() if ln.startswith("ERROR:")]
    if len(errs) != 1:
        return None
    m = _ERR.match(errs[0])
    if not m:
        return None
    try:
        items = ast.literal_eval(m.group(1))
    except (ValueError, SyntaxError):
        return None
    tools = []
    for item in items:
        im = _ITEM.match(str(item))
        if not im:
            return None
        tools.append(im.group("tool"))
    return tools or None


def import_closure(names: set[str], scripts: Path) -> set[str]:
    r"""(e) 道具の file から、`.github/scripts/` の module の import を推移的にたどった file 名の集合 (道具自身を含む)。

    本文の指摘 (2026-12-20): 道具が import する lib だけを遅く (速く) する PR も、489 の秒を変えうる。読むのは 3 つ:
    `import x` と `from x import y` (関数の中のものも)。`importlib` か `__import__` を書く file では、script の名に当たる文字列の
    定数 (`"_lib_x"`) も (本文の 2 つ目の指摘: _lib_errata_closure の自己検査が 8 本の名を import_module に掛ける)。どの file でも、
    `"x.py"` の形の文字列の定数 (subprocess で別の script を回す道具)。多めに拾う向きなので安全側 (委ねない PR が増えるだけ)。

    >>> import tempfile
    >>> d = Path(tempfile.mkdtemp())
    >>> _ = (d / "t.py").write_text("import _a\ndef f():\n    from _b import x\nimport json\n")
    >>> _ = (d / "_a.py").write_text("from _c import y\n")
    >>> _ = (d / "_b.py").write_text("")
    >>> _ = (d / "_c.py").write_text("import _a\n")
    >>> sorted(import_closure({"t.py"}, d))
    ['_a.py', '_b.py', '_c.py', 't.py']
    >>> _ = (d / "u.py").write_text("import importlib\nfor n in ('_b', 'json'):\n    importlib.import_module(n)\n")
    >>> _ = (d / "v.py").write_text("run(['python3', '.github/scripts/_c.py'])\nNAME = '_b'\n")
    >>> sorted(import_closure({"u.py"}, d)), sorted(import_closure({"v.py"}, d))
    (['_b.py', 'u.py'], ['_a.py', '_c.py', 'v.py'])
    >>> sorted(import_closure({"_b.py"}, d))
    ['_b.py']
    """
    seen, todo = set(), [n for n in names if (scripts / n).is_file()]
    while todo:
        name = todo.pop()
        if name in seen:
            continue
        seen.add(name)
        try:
            tree = ast.parse((scripts / name).read_text(encoding="utf-8"))
        except (OSError, SyntaxError, ValueError):
            continue
        dynamic = any(isinstance(n, ast.Name) and n.id == "__import__" or isinstance(n, ast.Attribute) and n.attr == "import_module"
                      or isinstance(n, ast.Name) and n.id == "importlib" for n in ast.walk(tree))
        for node in ast.walk(tree):
            mods = ([a.name for a in node.names] if isinstance(node, ast.Import)
                    else [node.module] if isinstance(node, ast.ImportFrom) and node.module and not node.level else [])
            files = [m.split(".")[0] + ".py" for m in mods]
            if isinstance(node, ast.Constant) and isinstance(node.value, str):
                if node.value.endswith(".py"):
                    files.append(node.value.rsplit("/", 1)[-1])
                elif dynamic and node.value.isidentifier():
                    files.append(node.value + ".py")
            for f in files:
                if f not in seen and (scripts / f).is_file():
                    todo.append(f)
    return seen


def guarded_changes(changed: list[str], tool_files: set[str]) -> list[str]:
    """(e) PR が触った file のうち、489 の表の道具とその import 先 (`tool_files`) か、489 の本体・表 (速さを変えうる file)。

    >>> guarded_changes([".github/scripts/a.py", "LICENSES/x.md", ".github/scripts/checks_ci_verify.py"], {"a.py", "b.py"})
    ['.github/scripts/a.py', '.github/scripts/checks_ci_verify.py']
    >>> guarded_changes(["LICENSES/x.md", ".github/scripts/c.py"], {"a.py"})
    []
    >>> guarded_changes([".github/scripts/_lib_ci_selftests.py"], set())
    ['.github/scripts/_lib_ci_selftests.py']
    """
    return [f for f in changed if f in GUARD_FILES or (f.startswith(".github/scripts/") and f.rsplit("/", 1)[-1] in tool_files)]


def ci_489_line(log: str) -> tuple[int, int, int] | None:
    """(h) CI の log の 489 の OK の行の (本数, 並列, 秒)。無ければ None。

    >>> ci_489_line("x\\n2026-12-20T07:28:37Z OK: Check 489: 版確定日の道具 170 本が今の tree で動き、scripts の構文も通る (4 並列・45 秒)\\n")
    (170, 4, 45)
    >>> ci_489_line("OK: Check 489: 版確定日の道具 174 本が今の tree で動き、scripts の構文も通る (4 並列・54 秒)。重い順 (並列のときの秒): a.py --self-test 12\\n")
    (174, 4, 54)
    >>> ci_489_line("ERROR: Check 489: …") is None
    True
    """
    m = _OK.search(log)
    return (int(m.group(1)), int(m.group(2)), int(m.group(3))) if m else None


def decide(tools: list[str] | None, guarded: list[str], ci: dict | None, local_count: int, local_names: set[str]) -> tuple[bool, str]:
    """委ねるかを決める (純粋な関数・gh と git の結果を受け取る)。`ci` は {run, conclusion, sha_match, count}。

    >>> ci = {"run": 7, "conclusion": "success", "sha_match": True, "count": 170}
    >>> decide(["a.py"], [], ci, 170, {"a.py"})
    (True, 'DEFERRED-489: 手元の時間切れ 1 本 (a.py) を CI の run 7 (489 は 170 本で緑) に委ねた')
    >>> decide(None, [], ci, 170, {"a.py"})[1]
    '委ねない: 手元の ERROR が 489 の時間切れだけではない'
    >>> decide(["a.py"], [".github/scripts/a.py"], ci, 170, {"a.py"})[1]
    '委ねない: PR が 489 の道具・本体を触る (.github/scripts/a.py)'
    >>> decide(["a.py"], [], None, 170, {"a.py"})[1]
    '委ねない: head の SHA の Architecture pipeline の run が無い'
    >>> decide(["a.py"], [], {**ci, "sha_match": False}, 170, {"a.py"})[1]
    '委ねない: CI の run 7 は head の SHA の run ではない'
    >>> decide(["a.py"], [], {**ci, "conclusion": "failure"}, 170, {"a.py"})[1]
    '委ねない: CI の run 7 が success でない (failure)'
    >>> decide(["a.py"], [], {**ci, "count": 169}, 170, {"a.py"})[1]
    '委ねない: CI の 489 の本数 169 と手元の表の本数 170 が違う'
    >>> decide(["a.py"], [], {**ci, "count": None}, 170, {"a.py"})[1]
    '委ねない: CI の run 7 の log に 489 の OK の行が無い'
    >>> decide(["z.py"], [], ci, 170, {"a.py"})[1]
    '委ねない: 時間切れの道具が手元の表に無い (z.py)'
    """
    if not tools:
        return False, "委ねない: 手元の ERROR が 489 の時間切れだけではない"
    if guarded:
        return False, f"委ねない: PR が 489 の道具・本体を触る ({', '.join(guarded[:4])})"
    if not ci:
        return False, "委ねない: head の SHA の Architecture pipeline の run が無い"
    if not ci.get("sha_match"):
        return False, f"委ねない: CI の run {ci['run']} は head の SHA の run ではない"
    if ci.get("conclusion") != "success":
        return False, f"委ねない: CI の run {ci['run']} が success でない ({ci.get('conclusion')})"
    if ci.get("count") is None:
        return False, f"委ねない: CI の run {ci['run']} の log に 489 の OK の行が無い"
    if ci["count"] != local_count:
        return False, f"委ねない: CI の 489 の本数 {ci['count']} と手元の表の本数 {local_count} が違う"
    missing = [t for t in tools if t not in local_names]
    if missing:
        return False, f"委ねない: 時間切れの道具が手元の表に無い ({', '.join(missing)})"
    return True, (f"DEFERRED-489: 手元の時間切れ {len(tools)} 本 ({', '.join(tools[:6])}) を CI の run {ci['run']} "
                  f"(489 は {ci['count']} 本で緑) に委ねた")


def _gh(args: list[str]) -> str:
    return subprocess.run(["gh", *args], capture_output=True, text=True, timeout=120).stdout


def pick_run(runs: list[dict]) -> dict | None:
    """(g) head の SHA の run のうち、いちばん新しい 1 本 (gh は新しい順)。古い success へ遡らない (採掘の指摘・2026-12-20):
    rerun の後の最新が failure や実行中なら委ねない。

    >>> pick_run([{"databaseId": 2, "status": "completed", "conclusion": "failure"},
    ...           {"databaseId": 1, "status": "completed", "conclusion": "success"}])
    {'run': 2, 'conclusion': 'failure'}
    >>> pick_run([{"databaseId": 3, "status": "in_progress", "conclusion": ""}, {"databaseId": 1, "status": "completed", "conclusion": "success"}])
    {'run': 3, 'conclusion': 'in_progress'}
    >>> pick_run([]) is None
    True
    """
    if not runs:
        return None
    r = runs[0]
    return {"run": r["databaseId"], "conclusion": r.get("conclusion") if r.get("status") == "completed" else r.get("status")}


def ci_for_head(head: str) -> dict | None:
    """(g)(h) head の SHA の Architecture pipeline の最新の run と、success ならその log の 489 の本数。"""
    try:
        runs = json.loads(_gh(["run", "list", "--commit", head, "--workflow", WORKFLOW, "--limit", "5",
                               "--json", "databaseId,conclusion,headSha,status"]) or "[]")
    except (ValueError, subprocess.SubprocessError, OSError):
        return None
    picked = pick_run(runs)
    if not picked:
        return None
    line = ci_489_line(_gh(["run", "view", str(picked["run"]), "--log"])) if picked["conclusion"] == "success" else None
    return {**picked, "sha_match": runs[0].get("headSha") == head, "count": line[0] if line else None}


def main_trend(k: int = 3) -> str:
    """(f) main の最近の Architecture pipeline の run の 489 (結論・本数・秒)。赤か秒の伸びを統合が読む。"""
    try:
        runs = json.loads(_gh(["run", "list", "--branch", "main", "--workflow", WORKFLOW, "--limit", str(k),
                               "--json", "databaseId,conclusion,status,createdAt"]) or "[]")
    except (ValueError, subprocess.SubprocessError, OSError):
        return "main の 489: 取れなかった"
    parts = []
    for r in runs:
        line = ci_489_line(_gh(["run", "view", str(r["databaseId"]), "--log"])) if r.get("status") == "completed" else None
        parts.append(f"run {r['databaseId']} {r.get('conclusion') or r.get('status')}"
                     + (f" {line[0]} 本・{line[2]} 秒" if line else " (489 の OK の行なし)"))
    return "main の最近の 489: " + " / ".join(parts)


def local_table(wt: Path) -> tuple[int, dict[str, list[str]]]:
    """重ねた木の 489 の表: (本数, 道具の file → 最初の行の args)。"""
    code = ("import json, sys; sys.path.insert(0, '.github/scripts'); import measure_quote_drift as m; "
            "from _lib_ci_probe_table import tools489; rows = tools489(m._current_draft_version()); "
            "print(json.dumps([r[0] for r in rows]))")
    out = subprocess.run([sys.executable, "-c", code], cwd=wt, capture_output=True, text=True, timeout=120).stdout
    rows = json.loads(out.splitlines()[-1]) if out.strip() else []
    first: dict[str, list[str]] = {}
    for args in rows:
        first.setdefault(args[0], args)
    return len(rows), first


def solo_seconds(wt: Path, args: list[str], limit: int = 180) -> float | None:
    """(j) 時間切れの道具 1 本を単独で回した秒 (limit を越えたら None)。"""
    t = time.monotonic()
    try:
        subprocess.run([sys.executable, f".github/scripts/{args[0]}", *args[1:]], cwd=wt, capture_output=True, timeout=limit)
    except subprocess.TimeoutExpired:
        return None
    return time.monotonic() - t


def close_hint(tool: str, secs: float | None) -> str:
    """(j) 口を閉じる時かの 1 行。

    >>> close_hint("a.py", 25.0), close_hint("a.py", 42.4), close_hint("a.py", None)
    ('a.py を単独で 25 秒 —— 30 秒を下回った: 口を閉じる時 (env を外す)', 'a.py を単独で 42 秒 (30 秒を下回ったら口を閉じる時)', 'a.py を単独で 180 秒を越えた (30 秒を下回ったら口を閉じる時)')
    """
    if secs is None:
        return f"{tool} を単独で 180 秒を越えた (30 秒を下回ったら口を閉じる時)"
    if secs < CLOSE_BELOW:
        return f"{tool} を単独で {secs:.0f} 秒 —— 30 秒を下回った: 口を閉じる時 (env を外す)"
    return f"{tool} を単独で {secs:.0f} 秒 (30 秒を下回ったら口を閉じる時)"


def try_defer(stdout: str, changed: list[str], head: str, wt: Path, *, table=None, ci=None, solo=None, trend=None) -> tuple[bool, str]:
    r"""safe_merge の overlay_check から呼ぶ。委ねるなら (True, DEFERRED-489 の行と記録)、委ねないなら (False, 理由)。
    table / ci / solo / trend は自己検査で差し替える (既定は local_table / ci_for_head / solo_seconds / main_trend)。

    >>> import tempfile
    >>> wt = Path(tempfile.mkdtemp()); (wt / ".github/scripts").mkdir(parents=True)
    >>> _ = (wt / ".github/scripts/t.py").write_text("import _lib_x\n")
    >>> _ = (wt / ".github/scripts/_lib_x.py").write_text("")
    >>> out = "ERROR: Check 489: 版確定日に手で回す道具が動かない (['t.py: 60 秒で終わらない (1 本だけで回しても)'])。…\n"
    >>> fakes = dict(table=lambda w: (170, {"t.py": ["t.py", "--self-test"]}),
    ...              ci=lambda h: {"run": 9, "conclusion": "success", "sha_match": True, "count": 170},
    ...              solo=lambda w, a: 41.0, trend=lambda: "main の最近の 489: (fixture)")
    >>> print(try_defer(out, ["LICENSES/x.md"], "h", wt, **fakes)[1])
    DEFERRED-489: 手元の時間切れ 1 本 (t.py) を CI の run 9 (489 は 170 本で緑) に委ねた
    t.py を単独で 41 秒 (30 秒を下回ったら口を閉じる時)
    main の最近の 489: (fixture)
    >>> try_defer(out, [".github/scripts/_lib_x.py"], "h", wt, **fakes)
    (False, '委ねない: PR が 489 の道具・本体を触る (.github/scripts/_lib_x.py)')
    >>> try_defer("ERROR: Check 1: x\n", [], "h", wt, **fakes)
    (False, '委ねない: 手元の ERROR が 489 の時間切れだけではない')
    """
    table, ci = table or local_table, ci or ci_for_head
    solo, trend = solo or solo_seconds, trend or main_trend
    tools = timeout_tools(stdout)
    if not tools:
        return decide(tools, [], None, 0, set())
    count, first = table(wt)
    guarded = guarded_changes(changed, import_closure(set(first), wt / ".github/scripts"))
    ok, line = decide(tools, guarded, ci(head), count, set(first))
    if not ok:
        return False, line
    hint = close_hint(tools[0], solo(wt, first[tools[0]]))
    return True, f"{line}\n{hint}\n{trend()}"

if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        import doctest
        res = doctest.testmod()
        print(f"defer489 self-test: {res.attempted - res.failed} passed / {res.attempted}")
        sys.exit(1 if res.failed else 0)
    print(__doc__)
    sys.exit(2)
