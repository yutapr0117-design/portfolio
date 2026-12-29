#!/usr/bin/env python3
"""make_redline.py — ACD の 2 つの版の、条ごとの語の差 (redline) を 80 桁の plain text で出す。

**なぜ在るか (2026-11-15・50 の依頼)**: 審査者は新しいライセンスに「既存のものとの差」を求める ——
Chestek 氏 (2026-01-23) と Sado 氏 (2026-01-24) は redline か *"innovations only"* の抜粋を求めた
(`ACD-1.0.review-readings.md`)。計画の段 6b は、本申請の前に出す版の新しい語を 1.0 との差としてオーナーが
license-discuss へ出す (1.5 以降は下の総替えで 1.0 と条ごとに比べられないので、1.6 には
CHANGES-ACD-1.6-FROM-1.0.txt を使う・`SUBMISSION-MATERIALS.md` §0e)。差を手で作ると、条の対応を取り違え (1.0 と 1.1 以降は条番号がずれる) 語を落とす。

**出すもの**: 新しい版の条の順に、条ごとに (a) 変わらない / (b) 変わった (語の差を `[-旧-]{+新+}` で) /
(c) 新設 / (d) 前の版にだけ在る、を出す。前文と節の見出しも同じ扱い。各行は 80 桁以内、ASCII のまま。
冒頭に 2 つの入力の file 名・sha256・語数を書く (どの本文の差かを読み手が確かめられるように)。

**条の対応**: 1.0 → 1.1 は条番号が並べ替えられた。対応は `LICENSES/ACD-1.1-CHANGELIST.md` §0.5 の表を読む
(確定版に当て直した表・単一の出所。この道具に写さない)。1.1〜1.4 は条番号が同じ。1.5 の総替えは
比較を止める。1.0 を旧にした通常の redline は表を、
それ以外は同じ番号を当てる。表の行が読めなければ止まる (黙って同じ番号を当てない)。
表が結ばなかった条は、同じ節の結ばれていない条のうち語の並びが最も近いもの (比 0.5 以上) へ結ぶ (2026-11-23・`match_leftovers`)。
残る最高比率で同じ旧条・新条に複数候補がある場合は、番号の辞書順で選ばず、候補を診断して終了2にする。

**測っていないもの**: 法的効果。語の差は効果の差の証拠ではない。版番号と識別子の差も、そのまま差として出す。

使い方 (CI では回さない。出力は投稿の日・申請の日に作り、そのとき使った commit を書き添える):
    python3 .github/scripts/make_redline.py LICENSES/ACD-1.0.txt LICENSES/ACD-1.4.txt > redline.txt
    python3 .github/scripts/make_redline.py --changed-only LICENSES/ACD-1.3.txt LICENSES/ACD-1.4.txt
    python3 .github/scripts/make_redline.py --changed-only --context 8 LICENSES/ACD-1.0.txt LICENSES/ACD-1.4.txt
        # 変わった語の前後 8 語だけを残し、間を "..." にする (list に貼れる長さへ・2026-11-15。全文の redline は 1.0→1.4 で
        #   5,702 語あり、本体とほぼ同じ長さだった)
    python3 .github/scripts/make_redline.py --coverage LICENSES/ACD-1.3.txt LICENSES/ACD-1.4.txt
        # 段 7 の「差分の完全性」(2026-11-20・50 の依頼 (3)): 条ごとの語の差の塊 (hunk) それぞれについて、変更の一覧
        #   (CHANGES-ACD-N.M.txt か草案の冒頭の一覧) のどの箇条の引用が、その塊の新しい語 (無ければ消えた語) を覆うかを出す。
        #   覆う箇条は、その条を名指し (Section N.M・前文は Preamble)、引用 ("…") の中にその塊の語の連なりを持つもの。
        #   どの箇条にも覆われない塊は「述べられない変更」の候補 (読む人が決める・語の差は効果の差ではない)
"""
from __future__ import annotations

import difflib
import hashlib
import re
import sys
import textwrap
from pathlib import Path

from moved_clauses import referenced_clauses

ROOT = Path(__file__).resolve().parents[2]
RULE = "-" * 80
CLAUSE = re.compile(r"^  (\d+\.\d+)(?=[ \t]|\r?$)[ \t]*(.*?)(?=^  \d+\.\d+(?=[ \t]|\r?$)|^\d+\.[ \t]|^END OF TERMS|\Z)", re.M | re.S)
HEAD = re.compile(r"^(\d+)\.\s+(\S.*)$", re.M)
MAP_TABLE = ROOT / "LICENSES" / "ACD-1.1-CHANGELIST.md"


def parts(text: str) -> dict[str, str]:
    """{key: 空白を正規化した本文}。key は "preamble" / "head N" / "N.M"。区切り線より上 (草案の注記) は読まない。"""
    body = text.split(RULE, 1)[1] if RULE in text else text
    end = re.search(r"^END OF TERMS[ \t]*\r?$", body, re.M)
    if end:
        body = body[:end.start()]
    out: dict[str, str] = {}
    def add(key: str, value: str):
        if key in out:
            raise ValueError(f"duplicate part identifier {key!r}; no comparison was measured")
        out[key] = " ".join(value.split())
    pre = re.search(r"^PREAMBLE\b(.*?)(?=^1\.\s)", body, re.M | re.S)
    if pre:
        add("preamble", pre.group(1))
    for m in HEAD.finditer(body):
        add(f"head {m.group(1)}", m.group(2))
    for m in CLAUSE.finditer(body):
        add(m.group(1), m.group(2))
    return out


def version_of(path: Path, text: str) -> str:
    r"""Read one complete identity from the terms' title, never from editorial notes.

    >>> sample = "Version 1.4\nShort identifier: ACD-1.4\n1. DEFINITIONS\n  1.1 words\n"
    >>> version_of(Path("trial.txt"), sample)
    '1.4'
    >>> version_of(Path("trial.txt"), "Short identifier: ACD-1.0\n" + RULE + "\n" + sample)
    '1.4'
    >>> for bad in (sample.replace("ACD-1.4", "ACD-1.4.1"),
    ...             sample.replace("ACD-1.4", "ACD-1.4 (note)"),
    ...             sample.replace("Version 1.4", "Version 1.3"),
    ...             "Short identifier: ACD-1.4\n" + sample,
    ...             "Short identifier: ACD-1.4\n" + RULE + "\n1. DEFINITIONS\n  1.1 words",
    ...             "1. DEFINITIONS\n  1.1 Short identifier: ACD-1.4\n"):
    ...     try:
    ...         version_of(Path("trial.txt"), bad)
    ...     except ValueError:
    ...         print("rejected")
    rejected
    rejected
    rejected
    rejected
    rejected
    rejected
    """
    body = text.split(RULE, 1)[1] if RULE in text else text
    title = re.split(r"(?m)^(?:PREAMBLE\b|[0-9]+\.[ \t]|  [0-9]+\.[0-9]+\b|END OF TERMS\b)", body, maxsplit=1)[0]
    lines = [line.strip() for line in title.splitlines()]
    identifiers = [line for line in lines if line.startswith("Short identifier")]
    match = re.fullmatch(r"Short identifier: ACD-([0-9]+\.[0-9]+)", identifiers[0]) if len(identifiers) == 1 else None
    if not match:
        raise ValueError(f"{path}: the terms' title must contain one complete Short identifier")
    version = match[1]
    versions = [line for line in lines if re.match(r"Version\b", line)]
    if versions and versions != [f"Version {version}"]:
        raise ValueError(f"{path}: Version and Short identifier in the terms' title disagree or repeat")
    return version


def read_input(path: Path) -> tuple[str, str]:
    """照合する原本の bytes から hash を取り、解析用の文だけ従来どおり改行をそろえる。"""
    raw = path.read_bytes()
    text = raw.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
    return text, hashlib.sha256(raw).hexdigest()
def parse_10_map(text: str) -> dict[str, str | None]:
    r"""§0.5 の表を全行読めたときだけ返す。空欄や部分番号を削除・先頭番号へ縮めない。

    >>> table = "## 0.5 mapping\n\n| 1.0 | 1.1 (frozen) | reason |\n|---|---|---|\n"
    >>> rows = "| 1.2 Work | **1.3** | moved |\n| **15.2 / 15.3** | — | removed |\n| — | **16.5** | new |\n"
    >>> parse_10_map(table + rows)
    {'1.2': '1.3', '15.2': None, '15.3': None}
    >>> parse_10_map(table + rows + "\n## 0.6 next\n| not | a map | here |\n")
    {'1.2': '1.3', '15.2': None, '15.3': None}
    >>> parse_10_map(table + "| 1.2 Work | 1.3 | escaped \\| remark |\n")
    {'1.2': '1.3'}
    >>> bad = ["| 1.2 | 1.4 | duplicate |", "| 1.2 | 1.3 | same duplicate |",
    ...        "| 1.4 | 1.3 | duplicate destination |", "| 1.8 | | empty |",
    ...        "| 1.8 | unreadable | not a deletion |", "| 1.8 | 1.2 / 1.4 | two destinations |",
    ...        "| 1.8 / 1.9 | 1.2 | many to one |", "| 1.8x | 1.2 | partial source |",
    ...        "| 1.8 | 1.2.3 | partial destination |", "| 1.8 | 1.2x | partial destination |",
    ...        "| | 1.2 | empty source |", "| — | — | no mapping |", "| 1.8 | 1.2 | extra | cell |",
    ...        "| 1.8 / bad | 1.2 | partial list |", "| 1.8 / 1.9x | — | partial list |"]
    >>> for row in bad:
    ...     try:
    ...         parse_10_map(table + rows + row + "\n")
    ...     except ValueError:
    ...         pass
    ...     else:
    ...         raise AssertionError(row)
    >>> for unreadable in (table, "## 0.5 empty\n", table + rows + table + rows):
    ...     try:
    ...         parse_10_map(unreadable)
    ...     except ValueError:
    ...         pass
    ...     else:
    ...         raise AssertionError(unreadable)
    """
    sections = list(re.finditer(r"(?m)^## 0\.5(?:[ \t]|$)", text))
    if len(sections) != 1:
        raise ValueError("§0.5 の見出しが一つに定まらない")
    section = text[sections[0].end():].split("\n## ", 1)[0]
    rows = [line.strip() for line in section.splitlines() if line.lstrip().startswith("|")]
    cells = []
    for row in rows:
        # escaped | は説明欄に残す。区切りは直前の backslash が偶数個のときだけ。
        edges = [i for i, c in enumerate(row) if c == "|"
                 and (i - len(row[:i].rstrip("\\"))) % 2 == 0]
        if len(edges) != 4 or edges[0] != 0 or edges[-1] != len(row) - 1:
            raise ValueError(f"3 列として読めない行: {row}")
        cells.append([row[a + 1:b].strip().replace("**", "") for a, b in zip(edges, edges[1:])])
    if len(cells) < 3 or cells[0][0] != "1.0" or not re.match(r"1\.1(?:\s|\(|（|$)", cells[0][1]):
        raise ValueError("1.0 → 1.1 の表の見出しとデータ行が無い")
    if not all(re.fullmatch(r":?-+:?", cell) for cell in cells[1]):
        raise ValueError("表の区切り行を読めない")
    result: dict[str, str | None] = {}
    destinations: set[str] = set()
    for old, new, _why in cells[2:]:
        source = re.fullmatch(r"(\d+\.\d+(?:\s*/\s*\d+\.\d+)*)(?:\s+[^\d/].*)?", old)
        if old != "—" and not source:
            raise ValueError(f"旧番号を全体として読めない: {old!r}")
        if new != "—" and not re.fullmatch(r"\d+\.\d+", new):
            raise ValueError(f"新番号は単一番号か明示の削除 — が要る: {new!r}")
        old_numbers = re.findall(r"\d+\.\d+", source[1]) if source else []
        target = None if new == "—" else new
        if (not old_numbers and target is None) or (len(old_numbers) > 1 and target is not None):
            raise ValueError(f"対応を一意に読めない: {old!r} → {new!r}")
        if target is not None and target in destinations:
            raise ValueError(f"新番号が重複する: {target}")
        if target is not None:
            destinations.add(target)
        for old_number in old_numbers:
            if old_number in result:
                raise ValueError(f"旧番号が重複する: {old_number}")
            result[old_number] = target
    if not result:
        raise ValueError("旧番号を一つも読めない")
    return result


def map_from_10() -> dict[str, str | None]:
    """1.0 → 1.1 の部分表を読む。記載が無い番号だけ同じ番号へ対応させる。"""
    try:
        return parse_10_map(MAP_TABLE.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        print(f"ERROR: {MAP_TABLE.name} §0.5 の対応表を読めない: {error}", file=sys.stderr)
        raise SystemExit(2) from error


TEXT_MATCH_MIN = 0.5
MOVED_TABLE = ROOT / "LICENSES" / "ACD-1.4-CHANGELIST.md"  # 「条項の対応表（1.0 → 1.4）」の §15・§16 の表 (d7)


def moved_from_10() -> dict[str, tuple[str, str]]:
    """1.0 の条で、中身が 1.4 の別の条の一部へ移ったもの {1.0 の番号: (1.4 の番号, "the last sentence" か "")}。

    2026-11-24 (5e の案): redline は 1.0 §15.5 と §16.5 を「not in ACD-1.4」とだけ出し、list の審査者には不行使の規則と翻訳の
    扱いが消えたように読めた。語の近さでは 1.0 §15.5 → 1.4 §2.2 (0.36) と誤った組 1.0 §15.6 → 1.4 §11.1 (0.36) を分けられない
    ので、d7 が 1.0 と 1.4 の凍結した本文から作った対応表の「§X の末文」「§X の中」の行を読む。表が読めなければ空 (行き先を出さない)。
    """
    if not MOVED_TABLE.exists():
        return {}
    sec = MOVED_TABLE.read_text(encoding="utf-8").split("## 条項の対応表（1.0 → 1.4）", 1)
    out: dict[str, tuple[str, str]] = {}
    for row in (sec[1] if len(sec) > 1 else "").splitlines():
        m = re.match(r"^\| §(\d+\.\d+) \|[^|]*\| §(\d+\.\d+) ?の(末文|中) \|", row)
        if m:
            out[m.group(1)] = (m.group(2), "the last sentence of " if m.group(3) == "末文" else "")
    return out


def match_leftovers(A: dict[str, str], B: dict[str, str], to_new: dict[str, str | None]) -> dict[str, tuple[str, float]]:
    """表が結ばなかった 1.0 の条を、同じ節の結ばれていない新しい条のうち語の並びが最も近いものへ結ぶ (比 TEXT_MATCH_MIN 以上)。

    2026-11-23 (5e の報告・d7 の全文照合): 表は 1.0 → 1.1 の対応で、1.1 で消えて 1.2 / 1.3 で戻った条を追わない。1.0 §15.3
    (起草者不利の解釈の排除) は 1.4 §15.6 と字句同一 (比 1.00)、1.0 §15.2 (単数と複数) は 1.4 §15.5 とほぼ同じ (0.95) なのに、
    「新設」と「削除」に割れ、要約の new / removed が 2 件ずつ多かった。オーナーが list に出す材料なので、審査者には
    「起草者不利の規則を消して足し直した」と読める。同じ節の中だけで結ぶのは、節をまたぐ偶然の近さを避けるため。
    返り値: {旧の番号: (新の番号, 比)}。
    """
    import difflib
    clause = re.compile(r"\d+\.\d+")
    used = {v for v in to_new.values() if v and v in B}
    old_left = [k for k in A if clause.fullmatch(k) and to_new.get(k) not in B]
    new_left = [k for k in B if clause.fullmatch(k) and k not in used]
    pairs = sorted(((difflib.SequenceMatcher(None, A[o].split(), B[n].split()).ratio(), o, n)
                    for o in old_left for n in new_left if o.split(".")[0] == n.split(".")[0]), reverse=True)
    out: dict[str, tuple[str, float]] = {}
    taken: set[str] = set()
    while pairs:
        # 表や、より高い比率で確定した組が使う端点は次の判断へ残さない。
        pairs = [(r, o, n) for r, o, n in pairs
                 if r >= TEXT_MATCH_MIN and o not in out and n not in taken]
        if not pairs:
            break
        score = pairs[0][0]
        best = [(o, n) for r, o, n in pairs if r == score]
        old_counts = {o: sum(a == o for a, _ in best) for o, _ in best}
        new_counts = {n: sum(b == n for _, b in best) for _, n in best}
        ambiguous = [(o, n) for o, n in best if old_counts[o] > 1 or new_counts[n] > 1]
        if ambiguous:
            candidates = ", ".join(f"{o}->{n}" for o, n in sorted(ambiguous))
            raise ValueError(f"ambiguous clause text matches at similarity {score:.6f}: {candidates}; "
                             "clause numbers cannot break a similarity tie")
        # 同率でも端点を共有しない組は独立。番号の並びで一方を優先しない。
        for o, n in best:
            out[o] = (n, score)
            taken.add(n)
    return out


def wdiff(a: str, b: str, context: int | None = None) -> str:
    """語の差を [-旧-]{+新+} で。context を与えると、変わらない語の連なりは前後 context 語だけを残し、間を " ... " にする (出力は ASCII のまま)。

    >>> wdiff("one two three old four five six", "one two three new four five six", 0)
    '... [-old-] {+new+} ...'
    >>> wdiff("a old b old c", "a new b new c", 0)
    '... [-old-] {+new+} ... [-old-] {+new+} ...'
    >>> wdiff("one two three four old five six seven eight", "one two three four new five six seven eight", 1)
    '... four [-old-] {+new+} five ...'
    >>> wdiff("old", "new", 0)
    '[-old-] {+new+}'
    >>> wdiff("same old", "same new")
    'same [-old-] {+new+}'
    >>> wdiff("old", "new", -1)
    Traceback (most recent call last):
        ...
    ValueError: context must be a nonnegative integer
    """
    if context is not None and context < 0:
        raise ValueError("context must be a nonnegative integer")
    aw, bw = a.split(), b.split()
    out = []
    ops = difflib.SequenceMatcher(a=aw, b=bw, autojunk=False).get_opcodes()
    for n, (op, i1, i2, j1, j2) in enumerate(ops):
        if op == "equal":
            run = aw[i1:i2]
            if context == 0:
                out.append("...")
            elif context is not None and len(run) > 2 * context + 1:
                head = run[:context] if n > 0 else []
                tail = run[-context:] if context and n < len(ops) - 1 else []
                out.extend(head + ["..."] + tail)
            else:
                out.extend(run)
            continue
        if i2 > i1:
            out.append("[-" + " ".join(aw[i1:i2]) + "-]")
        if j2 > j1:
            out.append("{+" + " ".join(bw[j1:j2]) + "+}")
    return " ".join(out)


def fill(text: str, indent: str = "    ") -> str:
    return textwrap.fill(text, width=80, initial_indent=indent, subsequent_indent=indent,
                         break_long_words=False, break_on_hyphens=False)


def label(key: str) -> str:
    return {"preamble": "Preamble"}.get(key, f"Heading of Section {key[5:]}" if key.startswith("head ") else f"Section {key}")


def _words(s: str) -> list[str]:
    return [w for w in re.findall(r"[a-z0-9']+", s.lower())]


def coverage(A: dict[str, str], B: dict[str, str], bullets: list[str]) -> list[tuple[str, str, str, str]]:
    """条ごとの差の塊それぞれに、覆う箇条を当てる。返り値: [(条, 塊の短い表示, 当たり方, 箇条の頭)]。当たり方は quote (その条を名指す
    箇条の引用が塊の語の 3 語の連なりを持つ) / named (条を名指す箇条は在るが、引用は塊を覆わない —— 言い換えで述べた変更) / none
    (どの箇条もその条を名指さない —— 述べられない変更)。

    >>> [(key, level) for key, _show, level, _hit in coverage({}, {'1.1': 'New words.'}, [])]
    [('1.1', 'none')]
    >>> [(key, level) for key, _show, level, _hit in coverage({'1.1': 'Old words.'}, {}, [])]
    [('1.1', 'none')]
    >>> coverage({'1.1': 'old'}, {'1.1': 'use'}, ['Section 1.1 now says "abuse".'])[0][2]
    'named'
    >>> coverage({'1.1': 'old'}, {'1.1': 'use'}, ['Section 1.1 now says "use".'])[0][2]
    'quote'
    """
    named = []
    known = {key for key in set(A) | set(B) if re.fullmatch(r"\d+\.\d+", key)}
    for b in bullets:
        keys = referenced_clauses(b, known) | ({"preamble"} if re.search(r"\bPreamble\b", b) else set())
        keys |= {f"head {n}" for n in re.findall(r"[Hh]eading of Section (\d+)\b(?!\.\d)", b)}  # 節の見出し ("The heading of Section 11 …")
        quotes = " | ".join(" ".join(_words(q)) for q in (m.group(1) or m.group(2) for m in re.finditer(r'"([^"]+)"|“([^”]+)”', b)))
        named.append((keys, quotes, b))
    out = []
    # Added and removed clauses, headings, and preamble text are changes too.
    for key in dict.fromkeys([*B, *A]):
        old, new = A.get(key, ""), B.get(key, "")
        if old == new:
            continue
        aw, bw = old.split(), new.split()
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=aw, b=bw, autojunk=False).get_opcodes():
            if op == "equal":
                continue
            pw = _words(" ".join(bw[j1:j2])) or _words(" ".join(aw[i1:i2]))
            # 塊の語の 3 語の連なり (3 語に満たなければ塊の全部) のどれかが、その条を名指す箇条の引用の中に在れば「引用で覆う」
            grams = {" ".join(pw[i:i + 3]) for i in range(max(1, len(pw) - 2))} if pw else set()
            hit = next((b for keys, q, b in named if key in keys and any(g and f" {g} " in f" {q} " for g in grams)), "")
            level = "quote" if hit else ("named" if any(key in keys for keys, _q, _b in named) else "none")
            if not hit and level == "named":
                hit = next(b for keys, _q, b in named if key in keys)
            show = (f"[-{' '.join(aw[i1:i2])[:40]}-]" if i2 > i1 else "") + (f"{{+{' '.join(bw[j1:j2])[:40]}+}}" if j2 > j1 else "")
            out.append((key, show, level, hit[:70]))
    return out


def change_items(listing: str) -> list[str]:
    r"""Keep each change item's references and quotes together, excluding later notes.

    >>> change_items('    * Section 1.1 says "alpha\n      beta gamma".\n    * A word count.\n\n  Still open: Section 1.2 "other words".\n')
    ['Section 1.1 says "alpha beta gamma".', 'A word count.']
    >>> listing = '    * A word count.\n\n  What we know to differ in effect (readers have\n  found omissions):\n\n    1. Section 1.1 changes without a quotation.\n    2. Section 1.2 says "beta gamma delta".\n'
    >>> items = change_items(listing)
    >>> len(items)
    3
    >>> coverage({'1.1': 'old words'}, {'1.1': 'beta gamma delta'}, items)[0][2]
    'named'
    >>> change_items('    1. First item\n       continued.\n   10. Tenth item.\n\n  Still open:\n    1. This is not a change item.\n')
    ['First item continued.', 'Tenth item.']
    """
    items, current = [], []
    continuation = 0
    effect_heading = False
    for line in listing.splitlines():
        item = re.match(r"^ {3,4}(?:\*|[0-9]+\.)[ \t]+(?P<body>\S.*)$", line)
        if item:
            if current:
                items.append(" ".join(current))
            current = [" ".join(item["body"].split())]
            continuation = item.start("body")
            effect_heading = False
        elif not line.strip():
            effect_heading = False
        elif line.startswith("  What we know to differ in effect"):
            if current:
                items.append(" ".join(current))
                current = []
            effect_heading = True
        elif effect_heading and line.startswith("  "):
            continue
        elif current and line.startswith(" " * continuation):
            current.append(" ".join(line.split()))
        else:
            break  # A later paragraph is not part of the last change item.
    if current:
        items.append(" ".join(current))
    return items


def change_bullets(path: Path, text: str) -> list[str]:
    """現行の変更一覧、または凍結時に逐語保存された付録から変更の箇条を読む。

    凍結後の CHANGES file は案内だけなので、それを空の変更一覧として扱わない。
    """
    changes = path.with_name("CHANGES-" + path.name.replace("-DRAFT.txt", ".txt"))
    source = changes.read_text(encoding="utf-8") if changes.exists() else text.split(RULE, 1)[0]
    if "HAS BEEN FROZEN" in source.split("\n", 1)[0]:
        version = version_of(path, text)
        changelist = path.with_name(f"ACD-{version}-CHANGELIST.md")
        if not changelist.exists():
            raise ValueError(f"{changes.name} is a frozen pointer, but {changelist.name} is missing")
        appendix = re.search(r"(?ms)^## 付録:[^\n]*\n(.*?)(?=^## |\Z)", changelist.read_text(encoding="utf-8"))
        block = re.search(r"(?ms)^```[^\n]*\n(.*?)\n```", appendix[1]) if appendix else None
        if not block:
            raise ValueError(f"{changelist.name}: cannot read the verbatim frozen draft appendix")
        source = block[1]
    if "Changes in this draft" not in source:
        raise ValueError(f"{path.name}: cannot locate the change list; coverage was not measured")
    listing = source.split("Changes in this draft", 1)[1].partition("\n")[2]
    bullets = change_items(listing)
    if not bullets:
        raise ValueError(f"{path.name}: no change bullets were read; coverage was not measured")
    return bullets


def comparison_problem(va: str, vb: str, pa: Path, pb: Path, coverage_mode: bool = False) -> str | None:
    """通常の差分と coverage の両方で、番号が別の条を指す比較を止める。

    >>> p = ROOT / "LICENSES" / "ACD-1.4.txt"
    >>> comparison_problem("1.4", "1.5", p, p, True) is not None
    True
    >>> comparison_problem("1.5", "1.4", p, p) is not None
    True
    >>> comparison_problem("1.3", "1.4", p, p, True) is None
    True
    >>> comparison_problem("1.0", "1.4", p, p, True) is not None
    True
    """
    vk = lambda v: tuple(int(x) for x in v.split("."))
    lower, upper = sorted((vk(va), vk(vb)))
    directories = {ROOT / "LICENSES", pa.resolve().parent, pb.resolve().parent}
    for cm in sorted({cm for directory in directories for cm in directory.glob("CLAUSE-MAP-*-*.tsv")}):
        match = re.fullmatch(r"CLAUSE-MAP-(\d+\.\d+)-(\d+\.\d+)\.tsv", cm.name)
        if match and lower <= vk(match[1]) and vk(match[2]) <= upper:
            return (f"ACD-{match[2]} restates ACD-{match[1]} and renumbers its clauses, so a clause-by-clause comparison "
                    f"from ACD-{va} to ACD-{vb} would set different clauses side by side. Use the full text, "
                    f"CHANGES-ACD-{match[2]}.txt (what differs in effect) and {cm.name} (where each clause went).")
    if coverage_mode and (va == "1.0") != (vb == "1.0"):
        return "Coverage does not apply the ACD-1.0 clause map. Use the mapped redline; do not compare these clause numbers directly."
    if vk(va) > vk(vb):
        return "The old version must precede the new version; reverse clause mapping is not supported."
    return None


def empty_parts_problem(pa: Path, A: dict[str, str], pb: Path, B: dict[str, str]) -> str | None:
    """Do not count labels with no body, or a partly empty text, as readable clauses."""
    for path, parsed in ((pa, A), (pb, B)):
        operative = {key: body for key, body in parsed.items() if re.fullmatch(r"\d+\.\d+", key)}
        if not operative or not any(body.strip() for body in operative.values()):
            return f"ERROR: {path.name} contains no readable clauses; no comparison was measured."
        empty = [key for key, body in operative.items() if not body.strip()]
        if empty:
            return f"ERROR: {path.name} contains empty clauses ({', '.join(empty)}); no comparison was measured."
    return None


def redline_regressions() -> list[str]:
    """Empty input must fail in both CLI modes, while real additions and removals remain visible.

    >>> redline_regressions()
    []
    """
    from contextlib import redirect_stderr, redirect_stdout
    from io import StringIO
    from tempfile import TemporaryDirectory
    from unittest.mock import patch

    bad = []
    for value in (["-1"], ["no"], []):
        stdout, stderr = StringIO(), StringIO()
        with redirect_stdout(stdout), redirect_stderr(stderr):
            rc = main(["--context", *value])
        if rc != 2 or stdout.getvalue() or "nonnegative integer" not in stderr.getvalue():
            bad.append(f"invalid context {value} did not fail before comparison")
    if parts("1. HEADING\n\n  1.1\n\n  1.2 words\nEND OF TERMS\n") != {"head 1": "HEADING", "1.1": "", "1.2": "words"}:
        bad.append("an empty label consumed the following clause")
    same, extra = {"1.1": "same words"}, {"1.1": "same words", "1.2": "new clause words"}
    for old, new in ((same, extra), (extra, same)):
        if [r[0::2] for r in coverage(old, new, [])] != [("1.2", "none")]:
            bad.append("an added or removed clause disappeared")
    if coverage(same, same, []) or coverage(same, extra, ['Section 1.2 adds "new clause words".'])[0][2] != "quote":
        bad.append("unchanged or quoted addition control")
    header = "Changes in this draft\n    * Section 1.1 retains \"valid words\".\n" + RULE + "\nShort identifier: ACD-{version}\n"
    valid = "1. HEADING\n\n  1.1 valid words\nEND OF TERMS\n"
    unreadable = ["", "1. HEADING\n", "1. HEADING\n\n  1.1 \nEND OF TERMS\n",
                  "1. HEADING\n\n  1.1\n\n  1.2 words\nEND OF TERMS\n"]
    with TemporaryDirectory() as directory:
        paths = [Path(directory) / f"ACD-{version}.txt" for version in ("1.3", "1.4")]
        for body in [valid, *unreadable]:
            for which in (0, 1):
                for i, (path, version) in enumerate(zip(paths, ("1.3", "1.4"))):
                    path.write_text(header.format(version=version) + (body if i == which else valid), encoding="utf-8")
                for mode in ([], ["--coverage"]):
                    stdout, stderr = StringIO(), StringIO()
                    with redirect_stdout(stdout), redirect_stderr(stderr):
                        rc = main([*mode, *map(str, paths)])
                    expected = 0 if body == valid else 2
                    if rc != expected or (expected == 2 and (stdout.getvalue() or "no comparison was measured" not in stderr.getvalue())):
                        bad.append(f"input {which}, mode {mode}, body {body!r}: exit {rc}, expected {expected}")
        # §0.5 は部分表。明示の 1.2 → 1.3 が同番号の補完 1.3 → 1.3 と重なる場合。
        old, new = paths
        old.write_text(header.format(version="1.0") + "1. TERMS\n  1.2 Work\n  1.3 Dedicator\n", encoding="utf-8")
        new.write_text(header.format(version="1.4") + "1. TERMS\n  1.3 Work\n  1.4 Dedicator\n", encoding="utf-8")
        table = Path(directory) / "map.md"
        partial = "## 0.5 map\n| 1.0 | 1.1 | reason |\n|---|---|---|\n| 1.2 | 1.3 | moved |\n"
        for extra_row in ("", "| 1.3 | 1.4 | moved |\n"):
            table.write_text(partial + extra_row, encoding="utf-8")
            stdout, stderr = StringIO(), StringIO()
            with patch.dict(main.__globals__, MAP_TABLE=table), redirect_stdout(stdout), redirect_stderr(stderr):
                rc = main([str(old), str(new)])
            if extra_row:
                if rc or "Section 1.3 [ACD-1.0 1.2]: unchanged" not in stdout.getvalue():
                    bad.append("distinct clause mappings rejected or lost")
            elif rc != 2 or stdout.getvalue() or "1.2 and 1.3 -> 1.3" not in stderr.getvalue():
                bad.append("implicit same-number match masked an explicit clause mapping")
    return bad


def main(argv: list[str]) -> int:
    if argv == ["--self-test-duplicates"]:
        count, failed = duplicate_parts_selftest()
        print(f"self-test: {count - len(failed)}/{count} duplicate part checks passed" + (f" {failed}" if failed else ""))
        return 1 if failed else 0
    if argv == ["--input-hash-self-test"]:
        count, failed = input_hash_selftest()
        print(f"input-hash-self-test: {count - len(failed)}/{count} passed" + (f" {failed}" if failed else ""))
        return 1 if failed else 0
    if "--map-self-test" in argv:
        import doctest
        result = doctest.testmod()
        print(f"map self-test: {result.attempted - result.failed} passed")
        return 1 if result.failed else 0
    unknown = [arg for arg in argv if arg.startswith('--') and arg not in {'--help', '--changed-only', '--coverage', '--context', '--all'}]
    if unknown:
        print(f"ERROR: unknown option {unknown[0]}", file=sys.stderr)
        return 2
    if "--coverage" in argv:
        args = [a for a in argv if not a.startswith("--")]
        if len(args) != 2:
            print("ERROR: --coverage requires two input files", file=sys.stderr)
            return 2
        pa, pb = Path(args[0]), Path(args[1])
        ta, tb = pa.read_text(encoding="utf-8"), pb.read_text(encoding="utf-8")
        try:
            va, vb = version_of(pa, ta), version_of(pb, tb)
        except ValueError as error:
            print(f"ERROR: {error}", file=sys.stderr)
            return 2
        try:
            A, B = parts(ta), parts(tb)
        except ValueError as error:
            print(f"ERROR: {error}", file=sys.stderr)
            return 2
        if problem := comparison_problem(va, vb, pa, pb, coverage_mode=True) or empty_parts_problem(pa, A, pb, B):
            print(problem, file=sys.stderr)
            return 2
        try:
            bullets = change_bullets(pb, tb)
        except ValueError as error:
            print(f"ERROR: {error}", file=sys.stderr)
            return 2
        rows = coverage(A, B, bullets)
        n = {lv: sum(1 for r in rows if r[2] == lv) for lv in ("quote", "named", "none")}
        print(f"Coverage: {len(rows)} hunks in added, removed or changed parts of {pb.name} against {pa.name}: {n['quote']} covered by a quote in a "
              f"bullet that names the clause, {n['named']} in a clause a bullet names without a matching quote (check whether the bullet describes this hunk), {n['none']} in a clause no bullet names.")
        for key, show, lv, hit in rows:
            if lv != "quote" or "--all" in argv:
                print(f"  [{lv}] {label(key)}: {show}  <-  {hit or '-'}")
        return 1 if n["none"] else 0
    changed_only = "--changed-only" in argv
    context = None
    if "--context" in argv:
        at = argv.index("--context")
        try:
            context = int(argv[at + 1])
            if context < 0:
                raise ValueError
        except (IndexError, ValueError):
            print("ERROR: --context requires a nonnegative integer", file=sys.stderr)
            return 2
        argv = argv[:at] + argv[at + 2:]  # 値の位置だけを除く。0 という入力名や 00 / +1 の表記を壊さない。
    args = [a for a in argv if not a.startswith("--")]
    if len(args) != 2 or "-h" in argv or "--help" in argv:
        print(__doc__)
        return 0 if ("-h" in argv or "--help" in argv) else 2
    pa, pb = Path(args[0]), Path(args[1])
    (ta, ha), (tb, hb) = read_input(pa), read_input(pb)
    try:
        va, vb = version_of(pa, ta), version_of(pb, tb)
    except ValueError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2
    try:
        A, B = parts(ta), parts(tb)
    except ValueError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2
    if problem := comparison_problem(va, vb, pa, pb) or empty_parts_problem(pa, A, pb, B):
        print(problem, file=sys.stderr)
        return 2
    m10 = map_from_10() if va == "1.0" and vb != "1.0" else {}
    to_new = {k: (m10.get(k, k) if re.fullmatch(r"\d+\.\d+", k) else k) for k in A}
    try:
        by_text = match_leftovers(A, B, to_new) if m10 else {}
    except ValueError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2
    to_new.update({o: nk for o, (nk, _r) in by_text.items()})
    # 表の中だけでなく、同番号の補完と本文照合を含む最終的な対応も一意にする。
    from_old: dict[str, str] = {}
    for source, target in to_new.items():
        if target is None or target not in B:
            continue
        if target in from_old:
            print(f"ERROR: ambiguous clause mapping: {from_old[target]} and {source} -> {target}; "
                  "no comparison was measured.", file=sys.stderr)
            return 2
        from_old[target] = source
    wa = len((ta.split(RULE, 1)[1] if RULE in ta else ta).split())
    wb = len((tb.split(RULE, 1)[1] if RULE in tb else tb).split())
    print(f"Redline: ACD-{va} -> ACD-{vb}, clause by clause, in the order of ACD-{vb}.")
    print(f"  Old: {pa.name}  sha256 {ha[:16]}  {wa} words")
    print(f"  New: {pb.name}  sha256 {hb[:16]}  {wb} words")
    print("  [-words-] are in the old text only; {+words+} are in the new text only.")
    if m10:
        print(f"  Clause numbers of ACD-1.0 are matched to ACD-{vb} by the table in")
        print("  LICENSES/ACD-1.1-CHANGELIST.md section 0.5; where a number moved, the")
        print("  old number is shown in brackets. A clause the table leaves unmatched is")
        print("  matched by text to the most similar unmatched clause of the same section,")
        print(f"  if the similarity of their words is at least {TEXT_MATCH_MIN}; the bracket")
        print("  then says \"matched by text\" and gives the similarity.")
    print("  Word differences are not differences of legal effect.")
    print()
    counts = {"unchanged": 0, "changed": 0, "new": 0, "removed": 0}  # new = 旧版に無い / removed = 新版に無い
    for key in B:
        old = from_old.get(key)
        via = next((f", matched by text {r:.2f}" for o2, (nk, r) in by_text.items() if nk == key), "")
        tag = label(key) + (f" [ACD-{va} {old}{via}]" if old and (old != key or via) else "")
        if old is None or old not in A:
            counts["new"] += 1
            # 番号の使い回し (2026-11-15・50 の検証): 1.0 の §15.5 / §15.6 は 1.1 で消え、1.2 / 1.3 が同じ番号に別の条を
            #   置いた。「new」とだけ書くと、旧版の同じ番号の条が消えて新しく出たのか取り違える
            reused = f" (ACD-{va} also has a Section {key}, with other content; see below)" if key in A else ""
            print(fill(f"{tag}: not in ACD-{va}{reused}", indent=""))
            print(fill("{+" + B[key] + "+}"))
            print()
        elif A[old] == B[key]:
            counts["unchanged"] += 1
            if not changed_only:
                print(f"{tag}: unchanged")
                print()
        else:
            counts["changed"] += 1
            print(f"{tag}: changed")
            print(fill(wdiff(A[old], B[key], context)))
            print()
    moved = moved_from_10() if m10 and vb == "1.4" else {}
    for key in A:
        if to_new.get(key) not in B:
            counts["removed"] += 1
            now = f" (ACD-{vb} uses the number {key} for other content)" if key in B else ""
            print(fill(f"{label(key)} of ACD-{va}: not in ACD-{vb}{now}", indent=""))
            if key in moved:
                counts["moved into another section"] = counts.get("moved into another section", 0) + 1
                print(fill(f"Its content is now in {moved[key][1]}Section {moved[key][0]} of ACD-{vb} (by the table in "
                           f"LICENSES/{MOVED_TABLE.name}, section on clause numbers 1.0 to 1.4).", indent=""))
            print(fill("[-" + A[key] + "-]"))
            print()
    print(fill("Summary: " + ", ".join(f"{v} {k}" for k, v in counts.items() if k != "moved into another section")
               + (f" (of the removed, {counts['moved into another section']} moved into another section)"
                  if counts.get("moved into another section") else "") + ".", indent=""))
    return 0


def duplicate_parts_selftest():
    """重複で失われる禁止・許可を合成入力で再現し、通常差分と被覆の両入口を当てる。"""
    from contextlib import redirect_stderr, redirect_stdout
    from io import StringIO
    from tempfile import TemporaryDirectory

    valid = "1. TERMS\n  1.1 You may copy the Work.\nEND OF TERMS\n"
    cases = [
        ("unique labels", valid, True),
        ("conflicting duplicate clause", valid.replace("  1.1", "  1.1 You may not copy the Work.\n  1.1", 1), False),
        ("identical duplicate clause", valid.replace("  1.1", "  1.1 You may copy the Work.\n  1.1", 1), False),
        ("conflicting duplicate heading", valid.replace("1. TERMS", "1. ANOTHER HEADING\n1. TERMS"), False),
        ("identical duplicate heading", valid.replace("1. TERMS", "1. TERMS\n1. TERMS"), False),
        ("duplicates outside terms", valid + valid, True),
    ]
    failed, count = [], 0
    with TemporaryDirectory(prefix="acd-redline-duplicates-") as directory:
        paths = [Path(directory) / f"ACD-{version}.txt" for version in ("1.3", "1.4")]
        for label, body, good in cases:
            for side in (0, 1):
                for i, (path, version) in enumerate(zip(paths, ("1.3", "1.4"))):
                    header = f'Changes in this draft\n    * Section 1.1 retains "You may copy the Work".\n{RULE}\nShort identifier: ACD-{version}\n'
                    path.write_text(header + (body if i == side else valid), encoding="utf-8")
                for mode in ([], ["--coverage"]):
                    count += 1
                    output, error = StringIO(), StringIO()
                    with redirect_stdout(output), redirect_stderr(error):
                        code = main([*mode, *map(str, paths)])
                    if code != (0 if good else 2) or (not good and (output.getvalue() or "duplicate part identifier" not in error.getvalue())):
                        failed.append(f"{label}, side {side}, mode {mode}")
    return count, failed


def input_hash_selftest() -> tuple[int, list[str]]:
    """実入口の表示を原本の bytes と照合し、改行だけの差を本文の変更にはしない。"""
    from contextlib import redirect_stdout
    from io import StringIO
    from tempfile import TemporaryDirectory

    failed, count = [], 0
    body = "1. TERMS\n  1.1 You may copy the Work.\nEND OF TERMS\n"
    formats = (("LF", "\n", True), ("CRLF", "\r\n", True), ("CR", "\r", True),
               ("mixed", None, True), ("no final newline", "\n", False))
    with TemporaryDirectory(prefix="acd-redline-input-hash-") as directory:
        paths = [Path(directory) / f"ACD-{version}.txt" for version in ("1.3", "1.4")]
        for label, ending, final in formats:
            for side in (0, 1):
                for i, (path, version) in enumerate(zip(paths, ("1.3", "1.4"))):
                    text = RULE + "\n" + f"Short identifier: ACD-{version}\n" + body
                    if i == side:
                        text = text.replace("\n", ending) if ending is not None else text.replace("\n", "\r\n", 1)
                        if not final:
                            text = text.rstrip("\r\n")
                    path.write_bytes(text.encode("utf-8"))
                originals = [path.read_bytes() for path in paths]
                for mode in ([], ["--changed-only"]):
                    count += 1
                    output = StringIO()
                    with redirect_stdout(output):
                        code = main([*mode, *map(str, paths)])
                    shown = re.findall(r"^  (?:Old|New): .*?  sha256 ([0-9a-f]+) ", output.getvalue(), re.M)
                    expected = [hashlib.sha256(raw).hexdigest()[:16] for raw in originals]
                    if code or shown != expected or "2 unchanged, 0 changed, 0 new, 0 removed." not in output.getvalue():
                        failed.append(f"{label}, side {side}, mode {mode}")
                    if [path.read_bytes() for path in paths] != originals:
                        failed.append(f"input changed: {label}, side {side}")
    return count, failed


if __name__ == "__main__":
    if sys.argv[1:] == ["--identity-self-test"]:
        import doctest
        result = doctest.testmod()
        print(f"redline identity self-test: {result.attempted - result.failed} passed")
        sys.exit(1 if result.failed else 0)
    if sys.argv[1:] == ["--change-items-self-test"]:
        import doctest
        result = doctest.testmod()
        print(f"redline change items self-test: {result.attempted - result.failed} passed")
        sys.exit(1 if result.failed else 0)
    sys.exit(main(sys.argv[1:]))
