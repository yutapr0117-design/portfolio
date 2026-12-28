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

HEAD = re.compile(r"Measured on (?P<date>\d{4}-\d{2}-\d{2})(?: on the frozen texts)? with the sentence splitter of "
                  r"`measure_clause_clarity\.py`, (?:the draft's|ACD-(?P<ver>\d+\.\d+)'s) sentences are ")
# 文の主語が凍結した版 (2026-12-25 から「ACD-1.6's sentences」) のときは、その版の本文を測る (2026-12-28・機械層 d39bc1):
#   入口の文がこの形へ書き換わった後、HEAD が "the draft's" だけを読んでいたので clarity_sites は ([], []) を返して黙り、
#   週次 probe の 460 (x) の mutation (30.4 → 930.4) が SURVIVED した (issue 21831)。道具の名を書いた文が HEAD に合わなければ誤りにする。
TOOL_MENTION = "with the sentence splitter of `measure_clause_clarity.py`"
DIR = re.compile(r"(?P<dir>longer than ACD-1\.4's on|shorter than ACD-1\.4's on|the same on)\b")
# 項ごとの数 (2026-12-13・議題 115: 45 語超の割合が 1.4 と同じになり、1 つの向きの形では読めなくなった —— 向きは項ごとに、直前の
#   向きの句 (longer / shorter than ACD-1.4's on・the same on) が決める)。against の後は 1.4 の値 (同じの項では書かない)
ITEM = {
    "mean": (re.compile(r"the mean \((?P<v>[\d.]+) words(?: against (?P<o>[\d.]+))?\)"), 2, "{:.1f}"),
    "share": (re.compile(r"the share over 45 words \((?P<v>[\d.]+)%(?: against (?P<o>[\d.]+)%)?\)"), 5, "{:.1f}"),
    "max": (re.compile(r"the longest \((?P<v>\d+) words(?: against (?P<o>\d+))?\)"), 4, None),
    "median": (re.compile(r"the median \((?P<v>[\d.]+)(?: words)?(?: against (?P<o>[\d.]+))?\)"), 3, None),
}
NAMES = {"mean": "平均", "share": "45 語超の割合", "max": "最長", "median": "中央値"}


def _fmt(x) -> str:
    return str(int(x)) if float(x) == int(x) else str(x)


def clarity_sites(lic: Path, skip=lambda _name: False, today: str | None = None) -> tuple[list[dict], list[str]]:
    r"""(場所, 誤り)。場所は file 全体の位置 ("abs")。文が無ければ ([], [])。

    >>> s = ("Measured on 2026-12-01 with the sentence splitter of `measure_clause_clarity.py`, the draft's sentences are longer than "
    ...      "ACD-1.4's on the mean (9.0 words against 8.0), the share over 45 words (1.0% against 0.0%) and the longest "
    ...      "(9 words against 8), and the same on the median (7); other.")
    >>> rows = {"draft": ("d", 3, 10.0, 7, 12, 2.0, 0, 0), "1.4": ("f", 3, 8.0, 7, 8, 0.0, 0, 0)}
    >>> sites, errs = _sites_for(Path("R.md"), s, rows, "2026-12-13")
    >>> [(x["old"], x["new"]) for x in sites if x["old"] != x["new"]], errs
    ([('2026-12-01', '2026-12-13'), ('9.0', '10.0'), ('1.0', '2.0'), ('9', '12')], [])
    >>> _sites_for(Path("R.md"), s, {"draft": ("d", 3, 9.0, 6, 9, 1.0, 0, 0), "1.4": rows["1.4"]}, "2026-12-13")[1]
    ['R.md: 中央値が "the same on" の向きに合わない (6 / 7) —— 比べの語は人が書き換える']
    >>> _sites_for(Path("R.md"), s, {"draft": ("d", 3, 7.0, 7, 9, 1.0, 0, 0), "1.4": rows["1.4"]}, "2026-12-13")[1]
    ['R.md: 平均が "longer than ACD-1.4\'s on" の向きに合わない (7.0 / 8.0) —— 比べの語は人が書き換える']
    >>> s2 = ("Measured on 2026-12-13 with the sentence splitter of `measure_clause_clarity.py`, the draft's sentences are longer than "
    ...       "ACD-1.4's on the mean (29.3 words against 28.9) and the longest (118 words against 93), and the same on the share over "
    ...       "45 words (14.7%) and the median (25); other.")
    >>> r2 = {"draft": ("d", 9, 29.3, 25, 118, 14.7, 0, 0), "1.4": ("f", 9, 28.9, 25, 93, 14.7, 0, 0)}
    >>> [(x["old"], x["new"]) for x in _sites_for(Path("R.md"), s2, r2, "2026-12-14")[0] if x["old"] != x["new"]], _sites_for(Path("R.md"), s2, r2, "2026-12-14")[1]
    ([], [])
    >>> _sites_for(Path("R.md"), s2.replace("the mean (29.3 words against 28.9) and ", ""), r2, "2026-12-14")[1]
    ['R.md: 文の長さの文が 平均 を名指さない (4 項 —— 平均・45 語超の割合・最長・中央値 —— をそれぞれ 1 度)']
    >>> HEAD.search("Measured on 2026-12-25 on the frozen texts with the sentence splitter of `measure_clause_clarity.py`, "
    ...             "ACD-1.6's sentences are shorter").group("date", "ver")
    ('2026-12-25', '1.6')
    >>> HEAD.search(s).group("ver") is None
    True
    """
    rv = lic / "REVIEWERS.md"
    if skip(rv.name) or not rv.exists():
        return [], []
    text = rv.read_text(encoding="utf-8")
    h = HEAD.search(text)
    if not h:
        return [], ([f"{rv.name}: 文の長さの道具の名を書いた文が在るのに、照らす形 (Measured on <日付> [on the frozen texts] with "
                     "the sentence splitter of … , the draft's / ACD-x.y's sentences are …) に合わない —— 黙って照らしを外さない"]
                    if TOOL_MENTION in text else [])
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from measure_clause_clarity import body, row
    if h.group("ver"):
        subj = lic / f"ACD-{h.group('ver')}.txt"
        if not subj.exists() or not (lic / "ACD-1.4.txt").exists():
            return [], [f"{rv.name}: 文の長さの文が名指す {subj.name} か ACD-1.4.txt が無い"]
    else:
        drafts = [p for p in sorted(lic.glob("ACD-*-DRAFT.txt")) if "HAS BEEN FROZEN" not in p.read_text(encoding="utf-8").split("\n", 1)[0]]
        if len(drafts) != 1 or not (lic / "ACD-1.4.txt").exists():
            return [], [f"{rv.name}: 文の長さの文を照らす草案 (ちょうど 1 つ) か ACD-1.4.txt が無い"]
        subj = drafts[0]
    rows = {"draft": row("draft", body(subj.read_text(encoding="utf-8"))),
            "1.4": row("1.4", body((lic / "ACD-1.4.txt").read_text(encoding="utf-8")))}
    return _sites_for(rv, text, rows, today or datetime.datetime.now(datetime.timezone.utc).date().isoformat())


def _sites_for(path: Path, text: str, rows: dict, today: str) -> tuple[list[dict], list[str]]:
    h = HEAD.search(text)
    stop = text.find(";", h.end())
    span_end = stop if stop >= 0 else len(text)
    dirs = [(m.start(), m.group("dir")) for m in DIR.finditer(text, h.end(), span_end)]
    d, f = rows["draft"], rows["1.4"]
    errs, sites, moved = [], [], False
    for key, (rx, col, fm) in ITEM.items():
        m = rx.search(text, h.end(), span_end)
        if not m:
            errs.append(f"{path.name}: 文の長さの文が {NAMES[key]} を名指さない (4 項 —— 平均・45 語超の割合・最長・中央値 —— をそれぞれ 1 度)")
            continue
        fmt = (lambda x, fm=fm: fm.format(x)) if fm else _fmt
        mine, old14 = d[col], f[col]
        before = [dd for pos, dd in dirs if pos < m.start()]
        direction = before[-1] if before else ""
        ok = {"longer than ACD-1.4's on": mine > old14, "shorter than ACD-1.4's on": mine < old14,
              "the same on": fmt(mine) == fmt(old14)}.get(direction, False)
        if not ok:
            errs.append(f"{path.name}: {NAMES[key]}が \"{direction or '（向きの句が無い）'}\" の向きに合わない ({fmt(mine)} / {fmt(old14)}) —— 比べの語は人が書き換える")
        if m.group("o") is not None and float(m.group("o")) != float(old14):
            errs.append(f"{path.name}: ACD-1.4 の{NAMES[key]} {m.group('o')} が実測 {fmt(old14)} と違う (1.4 は凍結 —— 数え方が変わったか)")
        new = fmt(mine)
        moved |= float(m.group("v")) != float(new)
        sites.append({"path": path, "line": text[:m.start("v")].count("\n") + 1, "abs": True, "start": m.start("v"),
                      "end": m.end("v"), "old": m.group("v"), "new": new, "what": f"入口の文の長さ ({key})"})
    sites.insert(0, {"path": path, "line": text[:h.start("date")].count("\n") + 1, "abs": True, "start": h.start("date"),
                     "end": h.end("date"), "old": h.group("date"), "new": today if moved else h.group("date"),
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
