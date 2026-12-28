"""_lib_swap_refresh.py — 出す版を替える日の対応表 (swap.json.xz) を、動いた冊に合わせ直す (apply_swap_table.py --refresh が使う)。

表の行は「元の字 → 替えた後の字」で、元の字は作った日の木のもの。冊が動くと当たらなくなる。手で直すと、直した人の変更が
替えた後の字から落ちる。ここは 3 つの字 (作った日の字・いまの字・替えた後の字) を語の単位で突き合わせる:
  - 冊の側の変更と、替える側の変更が、別の所に在る → 両方を入れた字にする
  - 同じ所に在る → 決めない。人へ渡す
同じ字が 2 か所以上に在る行は、前後の語を 1 か所に決まるまで足す。
"""
from __future__ import annotations

import difflib
import re
import subprocess
from collections import Counter
from pathlib import Path

TOKEN = re.compile(r"\s+|\w+|[^\w\s]")


def _ops(a: list[str], b: list[str]) -> list[tuple[int, int, list[str]]]:
    """a を b にする置き換え (a の始まり, 終わり, 入れる語)。同じ所は出さない。"""
    m = difflib.SequenceMatcher(None, a, b, autojunk=False)
    return [(i1, i2, b[j1:j2]) for tag, i1, i2, j1, j2 in m.get_opcodes() if tag != "equal"]


def merge3(base: str, ours: str, theirs: str) -> str | None:
    """base からの 2 つの変更を両方入れた字。触る所が重なるか接していれば None。

    >>> merge3("the 1.4 text is short", "the 1.4 text is very short", "the 1.7 text is short")
    'the 1.7 text is very short'
    >>> merge3("the 1.4 text", "the 1.5 text", "the 1.7 text") is None
    True
    """
    b = TOKEN.findall(base)
    x, y = _ops(b, TOKEN.findall(ours)), _ops(b, TOKEN.findall(theirs))
    if any(p[0] <= q[1] and q[0] <= p[1] and p != q for p in x for q in y):
        return None
    edits = x + [q for q in y if q not in x]
    for i, j, new in sorted(edits, key=lambda e: (e[0], e[1]), reverse=True):
        b[i:j] = new
    return "".join(b)


def moved_span(base: str, cur: str, a: int, z: int) -> tuple[int, int] | None:
    """base[a:z] に当たる cur の範囲。行で対応を取り、変わった行の中は語で取る。範囲の端が書き替わっていれば None。

    >>> moved_span("x\\none two three\\ny", "x\\nnew\\none two big three\\ny", 2, 15)
    (6, 23)
    """
    bl, cl = base.splitlines(True), cur.splitlines(True)
    bo, co = [0], [0]
    for rows, out in ((bl, bo), (cl, co)):
        for row in rows:
            out.append(out[-1] + len(row))
    pos = {}
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, bl, cl, autojunk=False).get_opcodes():
        if bo[i2] < a or bo[i1] > z:
            continue
        if tag == "equal":
            pos.update((bo[i1] + k, co[j1] + k) for k in (a - bo[i1], z - bo[i1]) if 0 <= k <= bo[i2] - bo[i1])
            continue
        p, q = TOKEN.findall(base[bo[i1]:bo[i2]]), TOKEN.findall(cur[co[j1]:co[j2]])
        for m in difflib.SequenceMatcher(None, p, q, autojunk=False).get_matching_blocks():
            u, v = bo[i1] + len("".join(p[:m.a])), co[j1] + len("".join(q[:m.b]))
            size = len("".join(p[m.a:m.a + m.size]))
            if u <= a < u + size:
                pos[a] = v + a - u
            if u < z <= u + size:
                pos[z] = v + z - u
    return (pos[a], pos[z]) if a in pos and z in pos and pos[a] < pos[z] else None


def widen(cur: str, a: int, z: int) -> tuple[int, int]:
    """cur[a:z] が 1 か所に決まるまで、前後を同じ行の中で広げ、足りなければ行を足す。

    >>> t = "p one q\\nr one s\\n"
    >>> t[slice(*widen(t, 10, 13))]
    'r one s'
    """
    while cur.count(cur[a:z]) > 1 and (a > 0 or z < len(cur)):
        left, right = cur.rfind("\n", 0, a) + 1, cur.find("\n", z)
        right = len(cur) if right < 0 else right
        a, z = (left, right) if (left, right) != (a, z) else (max(cur.rfind("\n", 0, max(a - 1, 0)) + 1, 0), z)
        if a == 0 and cur.count(cur[a:z]) > 1 and z == right:
            if z == len(cur):
                break
            after = cur.find("\n", z + 1)
            z = len(cur) if after == -1 else after
    return a, z


def refresh(row: dict, base: str, cur: str) -> tuple[dict | None, str]:
    """(合わせ直した行, 理由)。いまの冊に 1 か所だけ在る行はそのまま。決められない行は None。

    >>> r = {"line": 1, "old_text": "ACD-1.4 has 12 parts", "new_text": "ACD-1.7 has 10 parts"}
    >>> refresh(r, "ACD-1.4 has 12 parts", "ACD-1.4 now has 12 parts")[0]["new_text"]
    'ACD-1.7 now has 10 parts'
    >>> refresh(r, "ACD-1.4 has 12 parts", "ACD-1.4 has 13 parts")
    (None, '冊の変更と替える所が重なる')
    """
    old = row["old_text"]
    if cur.count(old) == 1:
        return row, ""
    hits = [m.start() for m in re.finditer(re.escape(old), base)] if old else []
    if not hits:
        return None, "作った日の木に在り処が無い"
    a = min(hits, key=lambda h: abs(base.count("\n", 0, h) + 1 - row["line"]))
    span = moved_span(base, cur, a, a + len(old))
    if span is None:
        return None, "端の字が書き替わったか、消えた"
    now = cur[span[0]:span[1]]
    new = row["new_text"] if now == old else merge3(old, now, row["new_text"])
    if new is None:
        return None, "冊の変更と替える所が重なる"
    x, y = widen(cur, *span)
    if cur.count(cur[x:y]) != 1:
        return None, "1 か所に決まらない"
    return {**row, "line": cur.count("\n", 0, x) + 1, "old_text": cur[x:y], "new_text": cur[x:span[0]] + new + cur[span[1]:y]}, "合わせ直した"


def refresh_table(table: dict, root: Path) -> tuple[Counter, list[str]]:
    """表の全行をいまの冊に合わせ、(理由ごとの数, 人が読む行) を返す。行は `at` に最後に当たった commit を持つ。

    `at` は、main に残る commit でなければ後で引けない。だから main との分岐点を書き、そこから LICENSES/ が動いた木では止まる。
    """
    def git(*args: str) -> subprocess.CompletedProcess:
        return subprocess.run(["git", *args], cwd=root, capture_output=True, text=True, encoding="utf-8")
    head = git("merge-base", "HEAD", "origin/main").stdout.strip()
    if not head or git("diff", "--quiet", head, "--", "LICENSES").returncode:
        raise ValueError("LICENSES/ が main との分岐点と違う。冊を触っていない木で回す")
    old, n, left = {}, Counter(), []
    for i, row in enumerate(table["entries"]):
        at, path = row.get("at", table["base"]), f"LICENSES/{row['file']}"
        if (at, path) not in old:
            old[at, path] = git("show", f"{at}:{path}").stdout
        cur = (root / path).read_text(encoding="utf-8") if (root / path).exists() else ""
        new, why = refresh(row, old[at, path], cur)
        n[why or "そのまま"] += 1
        if new is None:
            left.append(f"{row['file']}:{row['line']} [{why}] {' '.join(row['old_text'].split())[:90]}")
        else:
            table["entries"][i] = {**new, "at": head}
    return n, left
