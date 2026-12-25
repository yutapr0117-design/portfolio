#!/usr/bin/env python3
"""count_b_topics.py — 読んだ節が B1〜B15 のどれに当たったかを、会話の年代ごとに数える (頻度表の道具)。

**なぜ在るか (2026-11-16・30 の依頼・1c の段取り案)**: 未読 0・全節反映を満たした後、5 人で「審査で最初に問われる順」を
数で決め、入口 (REVIEWERS / SUBMISSION-MATERIALS) の答えの順に使う。節は 200 を越え、手で数えると数え方が人ごとに割れる
(2f の 604 と Check の 606 の型)。数え方を 1 つの道具に置く。

**数えるもの**:
  - 対象の節: LICENSES/*.md の `## 1.N` (comparison・REVISION-PROTOCOL・CHANGELIST・REFLECTION-BACKFILL を除く。Check 501b と同じ)。
  - 節の B#: 節の表の「ACD への当たり方」の列 (表の最後の列) と、節の末尾の「**反映**:」の行に出る B1〜B15。§1.242 より前の節は
    REFLECTION-BACKFILL の行の反映のセルの B# も足す。1 つの節で同じ B# は 1 回だけ数える (節ごとの有無)。
  - 決める側: 節の表の行の「誰が」の列 (2 列目) が census の DECIDERS に当たる行の B# を、別の列「決める側の行がある節」で数える。同じ節の同じ B# は該当行が複数あっても 1 回。
  - 年代: 見出しから記録日・編集注を除いた最初の年。無ければ「誰が」等の出所の列の年、次いで受領文の
    rounds/YYYY-MM-license-review/discuss 参照の年。帰属できなければ「不明」。背景の年や取得日を会話の年にしない。

**数えないもの (重要)**: 「最初に問われた」の順そのもの —— 節は我々が読んだ会話の記録で、審査の問いの母集団ではない。
読む順と選び方 (census の候補) の偏りがそのまま入る。出力は「我々の記録の中での頻度」であって、審査の頻度ではない。

使い方:
    python3 .github/scripts/count_b_topics.py              # B × 年代 (5 年ごと) の表と、B ごとの合計・決める側の行がある節の数
    python3 .github/scripts/count_b_topics.py --by-year    # 年ごと
    python3 .github/scripts/count_b_topics.py --sections B10   # その B に当たった節の一覧 (番号・文書・年)
    python3 .github/scripts/count_b_topics.py --destinations   # 反映の行き先 (条文・register・入口・なし) × B の節の数 (2f の合成の表)
"""
from __future__ import annotations

import collections
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from census_decision_statements import DECIDERS  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
L = ROOT / "LICENSES"
EXCLUDE = ("ACD-1.0.comparison.md", "ACD-1.0.comparison-families.md", "REVISION-PROTOCOL.md", "REFLECTION-BACKFILL.md")
B = re.compile(r"\bB(1[0-5]|[1-9])\b")
REFLECT = re.compile(r"^\*\*反映\*\*[:：](.*)$", re.M)
YEAR = re.compile(r"(?<!\d)(199[89]|20\d\d)(?!\d)")
DATE = r"\d{4}-\d{2}-\d{2}"
SOURCE_COLUMN = re.compile(r"^(?:誰|発言者|日付|日時|出典|source\b|date\b)|^型[（(]誰", re.I)
# 反映の行き先の種類 (2026-11-16・2f の合成の 3 つの表 —— 条文は 1c、register は 30、入口は 50 が持つ)
DEST = (("条文", re.compile(r"\b1c\b|THIRD|ACD-\d+\.\d+-")), ("register", re.compile(r"against #|#\d+|errata E\d+|\bE\d+\b|\bB\d+\b")),
        ("入口", re.compile(r"入口|SUBMISSION-MATERIALS|REVIEWERS|READY-TO-SUBMIT|QUESTION-INDEX")), ("なし", re.compile(r"なし（")))


def destinations(cell: str) -> set[str]:
    """明示された条文側の文書名は、1.4 と後継版を同じ分類で数える。

    >>> destinations('`ACD-1.5-CLARITY-TRIAL.md`')
    {'条文'}
    >>> destinations('`ACD-1.4-CHANGELIST.md`')
    {'条文'}
    >>> destinations('B13')
    {'register'}
    """
    return {name for name, rx in DEST if rx.search(cell)}


def table_cells(row: str) -> list[str]:
    r"""引用中のエスケープした縦棒で、誰がの列をずらさない。

    >>> table_cells('| x \\| y | McCoy Smith | B1 |')
    ['x \\| y', 'McCoy Smith', 'B1']
    """
    return [c.strip() for c in re.split(r'(?<!\\)\|', row.strip().strip('|'))]


def conversation_year(head: str, body: str) -> int | None:
    r"""記録・取得の日付を発言の年代へ変えず、帰属できる年を読む。

    >>> conversation_year('A statement（Piana 氏 2026-08-31）（B10 の材料・2026-11-29）', 'Background 2004.')
    2026
    >>> conversation_year('A reading（2026-11-29・license-review・2002-10）', '')
    2002
    >>> conversation_year('A reading（2026-11-29）', 'Background 2004.') is None
    True
    >>> conversation_year('A reading（2026-11-29）', '| 発言 | 誰が | 向き |\n| words | McCoy Smith 氏 2026-01-05 | B14 |')
    2026
    >>> conversation_year('A reading（2026-11-29）', 'Background 2004. rounds/2026-01-license-review-example.txt')
    2026
    >>> conversation_year('A reading（2026-11-29）', 'rounds/2026-11-29-license-review-past-observed.txt') is None
    True
    >>> conversation_year('A reading（2026-11-29）', '| Statement | **Source** | ACD |\n| words | McCoy Smith, 2026-01 | B1 |')
    2026
    """
    def note(match):
        text = match[1]
        if re.fullmatch(DATE, text.strip()):
            return ''  # 日付だけの注は記録日と区別できない。出所の欄へ戻る。
        if re.search(r'訂正|追記|追補|更新|収録|記録|取得|実測|オーナー指摘', text):
            text = re.sub(DATE, '', text)
        elif re.search(r'材料|議題|\bB\d+\b|against #', text):
            text = re.sub(r'[・、]\s*' + DATE + r'\s*$', '', text)
        lead = re.match('(' + DATE + r')[・、](.*)', text)
        if lead and YEAR.search(lead[2]) and not re.fullmatch(DATE, lead[2].strip()):
            text = lead[2]  # 「記録日・会話の年代」の既存の見出し。
        return '(' + text + ')'

    clean = re.sub(r'[（(]([^()（）]*)[）)]', note, head)
    years = YEAR.findall(clean)
    if years:
        return int(years[0])
    columns = []
    for line in body.splitlines():
        if not line.startswith('|'):
            columns = []
            continue
        cells = table_cells(line)
        heading = [i for i, cell in enumerate(cells) if SOURCE_COLUMN.search(cell.strip("*_` "))]
        if heading:
            columns = heading
            continue
        for index in columns:
            years = YEAR.findall(cells[index]) if index < len(cells) else []
            if years:
                return int(years[0])
    source = re.search(r'rounds/((?:19|20)\d\d)-\d\d-license-(?:review|discuss)', body)
    # YYYY-MM-DD で始まる保存名は取得日にも使われるので、発言日の根拠にしない。
    return int(source[1]) if source else None


def sections() -> list[dict]:
    out = []
    for p in sorted(L.glob("*.md")):
        if p.name in EXCLUDE or p.name.endswith("-CHANGELIST.md"):
            continue
        t = p.read_text(encoding="utf-8")
        hs = list(re.finditer(r"^## (.*)$", t, re.M))
        for i, heading in enumerate(hs):
            h = re.match(r"1\.(\d+)\b(.*)$", heading[1])
            if not h:
                continue
            body = t[heading.end(): hs[i + 1].start() if i + 1 < len(hs) else len(t)]
            head = h.group(2)
            year = conversation_year(head, body)
            bs, dec, dest = set(), set(), set()
            for row in re.findall(r"^\|(.+)\|\s*$", body, re.M):
                cells = table_cells(row)
                if len(cells) < 3 or set(cells[0]) <= set(":- "):
                    continue
                found = {f"B{m}" for m in B.findall(cells[-1])}
                bs |= found
                if DECIDERS.search(cells[1]):
                    dec |= found
            for v in REFLECT.findall(body):
                bs |= {f"B{m}" for m in B.findall(v)}
                dest |= destinations(v)
            out.append({"file": p.name, "num": int(h.group(1)), "year": year, "B": bs, "dec": dec,
                        "dest": dest})
    bf = L / "REFLECTION-BACKFILL.md"
    if bf.exists():
        idx = {}
        for s in out:
            idx.setdefault(s["num"], []).append(s)
        for row in re.findall(r"^\|(.+)\|\s*$", bf.read_text(encoding="utf-8"), re.M):
            cells = table_cells(row)
            m = re.search(r"(?:`?(ACD-1\.0\.[\w\-]+\.md)`?\s+|([a-z][\w\-]+)\s+)?1\.(\d+)$", cells[0]) if cells else None
            if not m or len(cells) < 2:
                continue
            f = m.group(1) or (f"ACD-1.0.{m.group(2)}.md" if m.group(2) else None)
            for s in idx.get(int(m.group(3)), []):
                if f is None or s["file"] == f:
                    s["B"] |= {f"B{x}" for x in B.findall(cells[1])}
                    s["dest"] |= destinations(cells[1])
    return out


def bucket(y: int | None, by_year: bool) -> str:
    if y is None:
        return "不明"
    return str(y) if by_year else f"{y - y % 5}–{y - y % 5 + 4}"


def main(argv: list[str]) -> int:
    if "-h" in argv or "--help" in argv:
        print(__doc__)
        return 0
    secs = sections()
    if "--sections" in argv:
        b = argv[argv.index("--sections") + 1]
        for s in sorted((s for s in secs if b in s["B"]), key=lambda s: (s["year"] or 0, s["num"])):
            print(f"§1.{s['num']}\t{s['file']}\t{s['year'] or '不明'}\t{'決める側の行あり' if b in s['dec'] else ''}")
        return 0
    if "--destinations" in argv:
        names = [n for n, _ in DEST]
        print(f"# 節 {len(secs)} の反映の行き先 (1 つの節は複数の行き先を持ちうる・行き先の読めない節 "
              f"{sum(1 for s in secs if not s['dest'])}) —— 我々の記録の中の数")
        print("| B | " + " | ".join(names) + " |")
        print("| :-- | " + " | ".join("--:" for _ in names) + " |")
        allb = sorted({b for s in secs for b in s["B"]}, key=lambda b: int(b[1:]))
        for b in allb + ["(B 無し)", "合計"]:
            row = [s for s in secs if (b in s["B"]) or (b == "(B 無し)" and not s["B"]) or b == "合計"]
            print(f"| {b} | " + " | ".join(str(sum(1 for s in row if n in s["dest"]) or "") for n in names) + " |")
        return 0
    by_year = "--by-year" in argv
    cols = sorted({bucket(s["year"], by_year) for s in secs}, key=lambda c: (c == "不明", c))
    tab = collections.defaultdict(collections.Counter)
    tot, dec = collections.Counter(), collections.Counter()
    for s in secs:
        for b in s["B"]:
            tab[b][bucket(s["year"], by_year)] += 1
            tot[b] += 1
        for b in s["dec"]:
            dec[b] += 1
    order = sorted(tot, key=lambda b: (-tot[b], int(b[1:])))
    print(f"# 節 {len(secs)} (B# を持つ節 {sum(1 for s in secs if s['B'])}・年代の読めない節 {sum(1 for s in secs if s['year'] is None)})"
          " —— 我々の記録の中での頻度であって、審査の問いの頻度ではない")
    print("| B | 合計（節） | うち決める側の行がある節 | " + " | ".join(cols) + " |")
    print("| :-- | --: | --: | " + " | ".join("--:" for _ in cols) + " |")
    for b in order:
        print(f"| {b} | {tot[b]} | {dec[b]} | " + " | ".join(str(tab[b][c] or "") for c in cols) + " |")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
