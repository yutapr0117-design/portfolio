r"""入口の文の長さの数 (REVIEWERS の "Measured on <日付> with the sentence splitter of `measure_clause_clarity.py`, …") を、
作業中の草案と ACD-1.4 の実測から導く場所 (2026-12-13・Claude Duet の #8838 が書いた文・統合とドシエの賛成)。

**なぜ在るか**: 草案の文の長さ (平均・45 語超の割合・最長・中央値) は採用のたびに動くが、入口の文は日付と道具を書いた手書きの数で、
Check 460 (x) の語数・条の数の照らしの外だった。議題 113 の採用で 1.6 の値が動く (45 語超 16.4 → 17.4%) ので、採用の PR が
`sync_stated_counts.py --apply` を 1 回回せば語数と一緒に直るようにする。草案の値が動いたら日付もその日へ書き直す
(数と日付が食い違うと「その日に測った」が偽になる)。比べの語 (longer / the same on the median) は人が書く判断なので書き換えず、
実測と向きが合わなくなったら誤りとして名指す。ACD-1.4 は凍結なので、その値は照らすだけで書き換えない。

    python3 .github/scripts/_lib_clarity_sites.py --self-test
"""
from __future__ import annotations

import datetime
import re
import sys
from pathlib import Path

SENT = re.compile(
    r"Measured on (?P<date>\d{4}-\d{2}-\d{2}) with the sentence splitter of `measure_clause_clarity\.py`, the draft's sentences are "
    r"(?P<dir>longer|shorter) than ACD-1\.4's on the mean \((?P<mean>[\d.]+) words against (?P<mean14>[\d.]+)\), the share over 45 "
    r"words \((?P<share>[\d.]+)% against (?P<share14>[\d.]+)%\) and the longest \((?P<max>\d+) words against (?P<max14>\d+)\), "
    r"and the same on the median \((?P<median>[\d.]+)\)")


def _fmt(x) -> str:
    return str(int(x)) if float(x) == int(x) else str(x)


def clarity_sites(lic: Path, skip=lambda _name: False, today: str | None = None) -> tuple[list[dict], list[str]]:
    r"""(場所, 誤り)。場所は file 全体の位置 ("abs")。文が無ければ ([], [])。

    >>> import tempfile
    >>> s = ("Measured on 2026-12-01 with the sentence splitter of `measure_clause_clarity.py`, the draft's sentences are longer than "
    ...      "ACD-1.4's on the mean (9.0 words against 8.0), the share over 45 words (1.0% against 0.0%) and the longest "
    ...      "(9 words against 8), and the same on the median (7)")
    >>> rows = {"draft": ("d", 3, 10.0, 7, 12, 2.0, 0, 0), "1.4": ("f", 3, 8.0, 7, 8, 0.0, 0, 0)}
    >>> sites, errs = _sites_for(Path("R.md"), s, rows, "2026-12-13")
    >>> [(x["old"], x["new"]) for x in sites if x["old"] != x["new"]], errs
    ([('2026-12-01', '2026-12-13'), ('9.0', '10.0'), ('1.0', '2.0'), ('9', '12')], [])
    >>> _sites_for(Path("R.md"), s, {"draft": ("d", 3, 9.0, 6, 9, 1.0, 0, 0), "1.4": rows["1.4"]}, "2026-12-13")[1]
    ['R.md: 中央値が ACD-1.4 と違う (6 / 7) のに "the same on the median" と書く —— 比べの語は人が書き換える']
    >>> _sites_for(Path("R.md"), s, {"draft": ("d", 3, 7.0, 7, 9, 1.0, 0, 0), "1.4": rows["1.4"]}, "2026-12-13")[1]
    ['R.md: 平均が "longer" の向きに合わない (7.0 / 8.0) —— 比べの語は人が書き換える']
    """
    rv = lic / "REVIEWERS.md"
    if skip(rv.name) or not rv.exists():
        return [], []
    text = rv.read_text(encoding="utf-8")
    if not SENT.search(text):
        return [], []
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from measure_clause_clarity import body, row
    drafts = [p for p in sorted(lic.glob("ACD-*-DRAFT.txt")) if "HAS BEEN FROZEN" not in p.read_text(encoding="utf-8").split("\n", 1)[0]]
    if len(drafts) != 1 or not (lic / "ACD-1.4.txt").exists():
        return [], [f"{rv.name}: 文の長さの文を照らす草案 (ちょうど 1 つ) か ACD-1.4.txt が無い"]
    rows = {"draft": row("draft", body(drafts[0].read_text(encoding="utf-8"))),
            "1.4": row("1.4", body((lic / "ACD-1.4.txt").read_text(encoding="utf-8")))}
    return _sites_for(rv, text, rows, today or datetime.datetime.now(datetime.timezone.utc).date().isoformat())


def _sites_for(path: Path, text: str, rows: dict, today: str) -> tuple[list[dict], list[str]]:
    m = SENT.search(text)
    d, f = rows["draft"], rows["1.4"]
    want = {"mean": f"{d[2]:.1f}", "share": f"{d[5]:.1f}", "max": _fmt(d[4]), "median": _fmt(d[3])}
    errs = []
    for g, v in (("mean14", f[2]), ("share14", f[5]), ("max14", f[4])):
        if float(m.group(g)) != float(v):
            errs.append(f"{path.name}: ACD-1.4 の値 {m.group(g)} が実測 {_fmt(v)} と違う (1.4 は凍結 —— 数え方が変わったか)")
    longer = m.group("dir") == "longer"
    for g, a, b, fm in (("平均", d[2], f[2], "{:.1f}"), ("45 語超の割合", d[5], f[5], "{:.1f}"), ("最長", d[4], f[4], "{}")):
        if (a > b) != longer:
            errs.append(f"{path.name}: {g}が \"{m.group('dir')}\" の向きに合わない ({fm.format(a)} / {fm.format(b)}) —— 比べの語は人が書き換える")
    if float(d[3]) != float(f[3]):
        errs.append(f"{path.name}: 中央値が ACD-1.4 と違う ({_fmt(d[3])} / {_fmt(f[3])}) のに \"the same on the median\" と書く —— 比べの語は人が書き換える")
    moved = any(float(m.group(g)) != float(v) for g, v in want.items())
    sites = [{"path": path, "line": text[:m.start(g)].count("\n") + 1, "abs": True, "start": m.start(g), "end": m.end(g),
              "old": m.group(g), "new": v, "what": f"入口の文の長さ ({g})"} for g, v in want.items()]
    sites.insert(0, {"path": path, "line": text[:m.start("date")].count("\n") + 1, "abs": True, "start": m.start("date"),
                     "end": m.end("date"), "old": m.group("date"), "new": today if moved else m.group("date"),
                     "what": "入口の文の長さの実測日 (値が動いたときだけ)"})
    return sites, errs


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        import doctest
        r = doctest.testmod(sys.modules[__name__])
        print(f"clarity-sites self-test: {r.attempted - r.failed} passed / {r.attempted}")
        sys.exit(1 if r.failed else 0)
    s, e = clarity_sites(Path(__file__).resolve().parents[2] / "LICENSES")
    for x in s:
        print(f"{x['what']}: {x['old']} -> {x['new']}")
    print("\n".join(e))
