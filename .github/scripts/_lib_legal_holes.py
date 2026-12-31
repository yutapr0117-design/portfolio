"""束 L の台帳 (ACD-<草案>-LEGAL-HOLES.md) の状態の列を数え、閉じ方の条件を照らす (2026-12-04・議題 81・ドシエの形・機械層)。

**なぜ在るか**: オーナー (2026-12-04)「人間の法的レビューが不要になるように、法的な隙や矛盾を「５人」で無くしてください」。議題 81 (甲) で、
隙と矛盾を台帳に全数で置き、門の前に閉じると決めた。「閉じた」と書く条件 (ドシエの規律) を記憶に委ねず、行ごとに機械が照らす:
  - 状態の語は 4 つの形だけ: `開いている`（`（起草の問い・欠陥ではない）` を添えてよい）/ `閉じた（効果が 1 つに決まる[・T<n>|・1.6 草案|・1.7 草案・§<n> / T<n>]）` /
    `閉じた（受け皿・法源で確かめた[・…]）` / `残る`（理由を同じ行に）。
  - `閉じた（受け皿・法源で確かめた…）` は、一次の法源の欄が rounds/ の在る写しを名指す (写しの無い法源で「穴でない」と書かない)。
  - 閉じた行の状態の欄の T<n> は、試作の冊 (ACD-*-TRIAL*.md) に在る (宙づりの試作の番号で閉じた形を拾う。案の欄は、これから出す
    試作を先に名指してよいので照らさない)。
  - 条の欄の §N.M・(x) は、草案に在る (台帳が古い番号のまま残る形を拾う)。
数えるのは ADVISORY (Check 504 の枝)。BLOCKING にするかは議題 81 の精度の後に合議で決める。
"""
from __future__ import annotations

import re
from collections import Counter
from pathlib import Path

STATE = re.compile(r"^(?:開いている(?:（起草の問い・欠陥ではない）)?|残る（(政策で残す|語で閉じない): [^）]+）"
                   r"|閉じた（(効果が 1 つに決まる|受け皿・法源で確かめた)"
                   r"(?:・(?:T\d+[a-z′]*|\d+\.\d+ 草案)|・\d+\.\d+ 草案・§\d+ / T\d+[a-z′]*)?）)$")
# 「残る」は 2 つの形だけ (議題 82 の後・統合とドシエ 2026-12-05): 政策で残す (語で閉じられるのに閉じないと選んだ —— 合議の議題が持つ) は
#   議題の番号を、語で閉じない (法の限りが残る) は rounds/ の一次の法源の写しを要する。括弧の無い「残る」は外れ
COLUMNS = ("LH", "型", "条", "隙", "発見元", "法域", "一次の法源", "案", "状態")


def _frozen(licenses: Path, version: str) -> bool:
    d = licenses / f"ACD-{version}-DRAFT.txt"
    return (licenses / f"ACD-{version}.txt").exists() or (
        d.exists() and "HAS BEEN FROZEN" in d.read_text(encoding="utf-8").split("\n", 1)[0])


def ledger_version(licenses: Path, version: str) -> str:
    r"""台帳を持つ版。作業場の版 (凍結していない草案の版) が自分の台帳を持たなければ、凍結した直前の版の台帳を引き継ぐ (2026-12-22・
    1.7 の台帳の形 (i)・ドシエの発議・5 人の票: 1.6 の LEGAL-HOLES の 4 冊を名を変えずに 1.7 の作業場の台帳とする)。

    引き継がないと、開く日に ledger_paths("1.7") が [] を返し、504 (閉じた行の根拠の語)・510 (開示の一覧と残る行の 1 対 1)・
    _lib_gate_pin が「台帳が無い」で黙る (安全網の規律 (3) の型)。凍結した版 (1.4 など) は引き継がない —— その版に台帳が無いのは事実。

    >>> import tempfile
    >>> with tempfile.TemporaryDirectory() as d:
    ...     L = Path(d)
    ...     _ = (L / "ACD-9.6-DRAFT.txt").write_text("THIS DRAFT HAS BEEN FROZEN AS ACD-9.6\n")
    ...     _ = (L / "ACD-9.6-LEGAL-HOLES.md").write_text("x")
    ...     _ = (L / "ACD-9.6-LEGAL-HOLES-CLOSED.md").write_text("x")
    ...     _ = (L / "ACD-9.7-DRAFT.txt").write_text("ACD-9.7 draft\n")
    ...     a = (ledger_version(L, "9.7"), [p.name for p in ledger_paths(L, "9.7")], ledger_version(L, "9.5"))
    ...     _ = (L / "ACD-9.6-DRAFT.txt").write_text("ACD-9.6 draft\n")  # 直前の版がまだ凍結していなければ引き継がない
    ...     b = ledger_version(L, "9.7")
    ...     _ = (L / "ACD-9.7-LEGAL-HOLES.md").write_text("x")  # 自分の台帳を作れば、それを使う
    ...     a, b, ledger_version(L, "9.7")
    (('9.6', ['ACD-9.6-LEGAL-HOLES.md', 'ACD-9.6-LEGAL-HOLES-CLOSED.md'], '9.5'), '9.7', '9.7')
    """
    if (licenses / f"ACD-{version}-LEGAL-HOLES.md").exists() or _frozen(licenses, version) \
            or not (licenses / f"ACD-{version}-DRAFT.txt").exists():
        return version
    m = re.fullmatch(r"(\d+)\.(\d+)", version)
    prev = f"{m.group(1)}.{int(m.group(2)) - 1}" if m and int(m.group(2)) > 0 else None
    if prev and _frozen(licenses, prev) and (licenses / f"ACD-{prev}-LEGAL-HOLES.md").exists():
        return prev
    return version


def ledger_path(licenses: Path, version: str) -> Path:
    return licenses / f"ACD-{ledger_version(licenses, version)}-LEGAL-HOLES.md"


def ledger_paths(licenses: Path, version: str) -> list[Path]:
    """台帳の冊の全部: 本冊 (ACD-<版>-LEGAL-HOLES.md) と、続きの冊 (ACD-<版>-LEGAL-HOLES-<名>.md・閉じた行の冊など)。
    2026-12-05 (ドシエの頼み): 本冊が byte の advisory (160,000) の手前に来たので、閉じた行を 2 冊目へ移しても、数え・閉じた根拠の照らし・
    次の手の口・入口の数が両方を読む。本冊が無ければ空 (続きの冊だけでは台帳と見ない)。"""
    main = ledger_path(licenses, version)
    if not main.exists():
        return []
    return [main] + sorted(p for p in licenses.glob(f"ACD-{ledger_version(licenses, version)}-LEGAL-HOLES-*.md") if p.is_file())


def ledger_text(licenses: Path, version: str) -> str:
    """全部の冊の文をつないだもの (行は冊をまたいで 1 つの台帳として数える)。"""
    return "\n".join(p.read_text(encoding="utf-8") for p in ledger_paths(licenses, version))


def ledger_notes(licenses: Path, version: str) -> tuple[list[int], list[str]]:
    r"""続きの冊に置いた「前の冊の行への注」(議題 154・2026-12-23): (注の在る LH の番号, 照らしの外れ)。

    1 冊目の残る行の冊が byte の advisory の手前に来て、既存の行への訂正・当て直しの注を行の中に足せなくなった。注は続きの冊の
    節に「**LH-<n> への注（<日付>・<書いた人>）**」で始まる段落で置き、節の頭の「**注の在る LH**: …」の 1 行がその番号を並べる。
    注が行から離れるので、行だけを読む人は訂正を見落とす —— 道具が「注あり」と出すための読み口。照らすのは 3 つ:
    一覧の行に在るのに注の段落が無い番号・注の段落が在るのに一覧に無い番号・台帳に行の無い番号への注。
    注を表の行 (行頭が「| LH-」) にした形は、rows が行として読み、duplicate_rows と列の数の照らしが拾う。

    >>> import tempfile
    >>> h = "| LH | 型 | 条 | 隙 | 発見元 | 法域 | 一次の法源 | 案 | 状態 |\n|---|---|---|---|---|---|---|---|---|\n"
    >>> r = lambda n: f"| LH-{n} | L1 | 1.1 | x | y | 全般 | — | — | 残る（政策で残す） |\n"
    >>> with tempfile.TemporaryDirectory() as td:
    ...     L = Path(td)
    ...     _ = (L / "ACD-9.6-LEGAL-HOLES.md").write_text(h)
    ...     _ = (L / "ACD-9.6-LEGAL-HOLES-REMAINING.md").write_text(h + r(3) + r(5))
    ...     two = L / "ACD-9.6-LEGAL-HOLES-REMAINING-2.md"
    ...     _ = two.write_text("**注の在る LH**: （まだ無い）\n\n" + h + r(11))
    ...     a = ledger_notes(L, "9.6")
    ...     _ = two.write_text("**注の在る LH**: LH-3・LH-5\n\n**LH-3 への注（2026-12-23・ドシエ）** 〔訂正〕x。LH-5 も同じ型。\n\n**LH-9 への注（2026-12-24・採掘）** y。\n\n" + h + r(11))
    ...     b = ledger_notes(L, "9.6")
    >>> a
    ([], [])
    >>> b
    ([3, 9], ['注の一覧に在るのに注の段落が無い: LH-5 (ACD-9.6-LEGAL-HOLES-REMAINING-2.md)', '注の段落が在るのに「注の在る LH」の一覧に無い: LH-9 (ACD-9.6-LEGAL-HOLES-REMAINING-2.md)', '台帳に行の無い LH への注: LH-9 (ACD-9.6-LEGAL-HOLES-REMAINING-2.md)'])
    """
    known = {int(m.group(1)) for r in rows(ledger_text(licenses, version)) if (m := re.match(r"LH-(\d+)", r.get("LH", "")))}
    noted: set[int] = set()
    out: list[str] = []
    for p in ledger_paths(licenses, version):
        text = p.read_text(encoding="utf-8")
        index = re.findall(r"(?m)^\*\*注の在る LH\*\*[:：][ \t]*(.*)$", text)
        heads = [int(n) for n in re.findall(r"(?m)^\*\*LH-(\d+) への注（", text)]
        if len(index) > 1:
            out.append(f"「注の在る LH」の行が {len(index)} つ在る ({p.name})")
        listed = sorted({n for cell in index for n in lh_ids(cell)})
        out += [f"注の一覧に在るのに注の段落が無い: LH-{n} ({p.name})" for n in listed if n not in heads]
        out += [f"注の段落が在るのに「注の在る LH」の一覧に無い: LH-{n} ({p.name})" for n in sorted(set(heads)) if n not in listed]
        out += [f"台帳に行の無い LH への注: LH-{n} ({p.name})" for n in sorted(set(heads)) if n not in known]
        noted |= set(heads)
    return sorted(noted), out


def note_mark(label: str, noted) -> str:
    """LH の札に「注あり」を添える (注が続きの冊に在る行・議題 154)。札は "LH-<n>" で始まる字、noted は番号の集まり。

    >>> note_mark("LH-54", [54]), note_mark("LH-5", [54]), note_mark("§2.6", [54])
    ('LH-54（注あり）', 'LH-5', '§2.6')
    """
    m = re.match(r"LH-(\d+)", label)
    return label + "（注あり）" if m and int(m.group(1)) in set(noted) else label


def duplicate_rows(licenses: Path, version: str) -> list[str]:
    """2 冊以上に在る LH の番号 (閉じた行を移したのに本冊から消し忘れた形)。"""
    seen: dict[str, str] = {}
    out = []
    for p in ledger_paths(licenses, version):
        for r in rows(p.read_text(encoding="utf-8")):
            if r["LH"] in seen and seen[r["LH"]] != p.name:
                out.append(f"{r['LH']} が {seen[r['LH']]} と {p.name} の両方に在る")
            seen.setdefault(r["LH"], p.name)
    return out


def misplaced_rows(licenses: Path, version: str) -> list[str]:
    r"""台帳の冊ごとの行の置き場所 (2026-12-13・ドシエの 4 冊への分冊 #8818): 続きの冊 REMAINING は「残る」の行だけ、CLOSED / CLOSED-<N>
    は「閉じた」の行だけを持ち、CLOSED の冊どうしは LH の番号の範囲が冊の順に重ならない (LH-60 まで CLOSED・LH-61 から CLOSED-2)。
    本冊は、REMAINING と CLOSED の冊が両方在るときに限り「開いている」の行だけを持つ (分けていない版の本冊は何でも持つ)。
    行を動かす道具は無く、ドシエが手で移すので、移し忘れ (閉じたのに本冊に残る・番号の逆の冊へ入る) を行き先とともに名指す
    (閉じた行は上端がその番号以上の最初の CLOSED の冊へ・どの上端も越えるなら最後の CLOSED の冊へ範囲を広げる)。

    >>> import tempfile
    >>> h = "| LH | 型 | 条 | 隙 | 発見元 | 法域 | 一次の法源 | 案 | 状態 |\n|---|---|---|---|---|---|---|---|---|\n"
    >>> r = lambda n, s: f"| LH-{n} | L1 | 1.1 | x | y | 全般 | — | — | {s} |\n"
    >>> with tempfile.TemporaryDirectory() as td:
    ...     L = Path(td)
    ...     _ = (L / "ACD-9.6-LEGAL-HOLES.md").write_text(h + r(1, "開いている") + r(2, "閉じた（効果が 1 つに決まる）"))
    ...     _ = (L / "ACD-9.6-LEGAL-HOLES-REMAINING.md").write_text(h + r(3, "残る（政策で残す）"))
    ...     _ = (L / "ACD-9.6-LEGAL-HOLES-CLOSED.md").write_text(h + r(4, "閉じた（x）") + r(9, "閉じた（x）"))
    ...     _ = (L / "ACD-9.6-LEGAL-HOLES-CLOSED-2.md").write_text(h + r(7, "閉じた（x）") + r(8, "残る（x）"))
    ...     misplaced_rows(L, "9.6")
    ['LH-2 (本冊・閉じた → CLOSED へ)', 'LH-8 (CLOSED-2・残る → REMAINING へ)', 'CLOSED と CLOSED-2 の番号の範囲が重なる (LH-9 ≥ LH-7)']

    残る行の続きの冊 REMAINING-<N> (議題 147・2026-12-23) も「残る」の行だけを持つ。番号の範囲は**片側だけ**照らす (決定の条件 (a)):
    続きの冊が在るとき、前の冊の頭 (表より前) の「LH-<n> から後は … `<次の冊の file 名>`」の行が境で、前の冊の行は n より小さい。
    境の行は次の冊の file 名を名指す行だけを読み、同じ冊へ番号の違う境が 2 つ在れば止める (本文の注・2026-12-23: 最初の
    「LH-<n> から後は」を拾う読みは、頭の別の文の同じ句を先に読んで偽の RED になる)。後の冊には下限を置かない
    (1.7 を開いた後に語の変わった LH-140 以下の行が「開いている」から「残る」へ戻っても、満ちた REMAINING でなく最後の冊へ置ける)。
    置き場の違う「残る」の行の行き先は、最後の REMAINING の冊 (0 行でも)。境の行が無ければそれを名指す。
    >>> with tempfile.TemporaryDirectory() as td:
    ...     L = Path(td)
    ...     _ = (L / "ACD-9.6-LEGAL-HOLES.md").write_text(h + r(1, "開いている") + r(5, "残る（語で閉じない）"))
    ...     _ = (L / "ACD-9.6-LEGAL-HOLES-REMAINING.md").write_text("LH-11 から後は `ACD-9.6-LEGAL-HOLES-REMAINING-2.md`\n" + h + r(3, "残る（政策で残す）") + r(12, "残る（x）"))
    ...     _ = (L / "ACD-9.6-LEGAL-HOLES-REMAINING-2.md").write_text(h + r(2, "残る（x）") + r(11, "残る（x）") + r(13, "閉じた（x）"))
    ...     _ = (L / "ACD-9.6-LEGAL-HOLES-CLOSED.md").write_text(h + r(4, "閉じた（x）"))
    ...     misplaced_rows(L, "9.6")
    ['LH-5 (本冊・残る → REMAINING-2 へ)', 'LH-13 (REMAINING-2・閉じた → CLOSED（最後の CLOSED の冊・範囲を広げる） へ)', 'REMAINING の境 (LH-11 から後は次の冊) を越える行: LH-12 (→ REMAINING-2 へ)']
    >>> with tempfile.TemporaryDirectory() as td:  # 0 行の REMAINING-2 も行き先・境の行が無ければ名指す
    ...     L = Path(td)
    ...     _ = (L / "ACD-9.6-LEGAL-HOLES.md").write_text(h + r(1, "開いている") + r(5, "残る（x）"))
    ...     _ = (L / "ACD-9.6-LEGAL-HOLES-REMAINING.md").write_text(h + r(3, "残る（x）"))
    ...     _ = (L / "ACD-9.6-LEGAL-HOLES-REMAINING-2.md").write_text(h)
    ...     _ = (L / "ACD-9.6-LEGAL-HOLES-CLOSED.md").write_text(h + r(4, "閉じた（x）"))
    ...     misplaced_rows(L, "9.6")
    ['LH-5 (本冊・残る → REMAINING-2 へ)', 'REMAINING の頭に、続きの冊 REMAINING-2 を名指す境の行「LH-<n> から後は … `ACD-9.6-LEGAL-HOLES-REMAINING-2.md`」が無い']

    頭の別の文の「LH-<n> から後は」(冊を名指さない) は境に読まない。同じ冊へ番号の違う境が 2 つ在れば止める:
    >>> with tempfile.TemporaryDirectory() as td:
    ...     L = Path(td)
    ...     _ = (L / "ACD-9.6-LEGAL-HOLES.md").write_text(h + r(1, "開いている"))
    ...     edge = "LH-11 から後は `ACD-9.6-LEGAL-HOLES-REMAINING-2.md`\n"
    ...     _ = (L / "ACD-9.6-LEGAL-HOLES-REMAINING.md").write_text("経緯: LH-4 から後は語が変わった。\n" + edge + h + r(3, "残る（x）") + r(10, "残る（x）"))
    ...     _ = (L / "ACD-9.6-LEGAL-HOLES-REMAINING-2.md").write_text(h + r(12, "残る（x）"))
    ...     first = misplaced_rows(L, "9.6")
    ...     _ = (L / "ACD-9.6-LEGAL-HOLES-REMAINING.md").write_text(edge + edge.replace("LH-11", "LH-9") + h + r(3, "残る（x）"))
    ...     first, misplaced_rows(L, "9.6")
    ([], ['REMAINING の頭に、続きの冊 REMAINING-2 への境の行が 2 つ在り番号が違う (LH-9・LH-11)。1 つにする'])
    """
    vols = ledger_paths(licenses, version)
    if len(vols) < 2:
        return []
    base = f"ACD-{version}-LEGAL-HOLES"
    name = {p: (p.stem[len(base) + 1:] if p.stem != base else "") for p in vols}
    # 続きの冊の家族 (2026-12-23・議題 147): REMAINING / REMAINING-<N> は「残る」、CLOSED / CLOSED-<N> は「閉じた」の行だけを持つ。
    #   以前は REMAINING を名で引き (want = {"REMAINING": "残る"})、REMAINING-2 を足すとその冊の行の置き場を照らさなかった
    family = {n: f.group(1) for n in name.values() if (f := re.fullmatch(r"(REMAINING|CLOSED)(?:-\d+)?", n))}
    split = "REMAINING" in family.values() and "CLOSED" in family.values()
    want = {"REMAINING": "残る", "CLOSED": "閉じた"}
    out, ranges, bad, remaining = [], [], [], []
    for p in vols:
        n = name[p]
        need = ("開いている" if split else None) if n == "" else want.get(family.get(n, ""))
        nums = []
        for row in rows(p.read_text(encoding="utf-8")):
            if "_bad" in row:
                continue
            st = row.get("状態", "")
            m = re.match(r"LH-(\d+)", row.get("LH", ""))
            if need and not st.startswith(need):
                bad.append((row.get("LH", "?"), int(m.group(1)) if m else 0, n or "本冊", st[:st.find("（")] if "（" in st else st[:6]))
            elif m and n in family:
                nums.append(int(m.group(1)))
        if n in family and nums:
            ranges.append((family[n], int(n[len(family[n]) + 1:] or 1), n, min(nums), max(nums)))
        if family.get(n) == "REMAINING":
            head = p.read_text(encoding="utf-8").split("\n| LH |", 1)[0]
            # 境の行は次の冊の file 名を名指す行だけ (2026-12-23・本文の注): 句だけを拾うと、頭の別の文の同じ句を先に読む
            edges = re.findall(r"LH-(\d+) から後は[^\n]*?" + re.escape(base) + r"-(REMAINING-\d+)\.md", head)
            remaining.append((int(n[len("REMAINING") + 1:] or 1), n, nums, edges))
    ranges.sort()
    remaining.sort()

    def books(fam: str) -> list[str]:
        return [r[2] for r in ranges if r[0] == fam] or sorted((x for x, f in family.items() if f == fam),
                                                                key=lambda x: int(x[len(fam) + 1:] or 1))

    def by_number(fam: str, num: int) -> str:
        # 上端がその番号以上の最初の冊、どの上端も越えるなら最後の冊 (範囲を広げる)
        fr = [r for r in ranges if r[0] == fam]
        for _, _, c, _, cmax in fr:
            if num <= cmax:
                return c
        last = books(fam)[-1]
        return f"{last}（最後の {fam} の冊・範囲を広げる）" if fam == "CLOSED" and fr and num > fr[-1][4] else last

    def dest(num: int, st: str) -> str:
        # 行き先 (2026-12-13・ドシエの頼み): 閉じた行は、上端がその番号以上の最初の CLOSED の冊 (無ければ最後の冊へ・範囲を広げる)
        if st.startswith("開いている"):
            return "本冊"
        if st.startswith("残る"):
            # 最後の REMAINING の冊 (0 行でも・片側の範囲・議題 147 の条件 (a))
            return remaining[-1][1] if remaining else "本冊"
        if st.startswith("閉じた") and books("CLOSED"):
            return by_number("CLOSED", num)
        return "?"
    out += [f"{lh} ({book}・{st} → {dest(num, st)} へ)" for lh, num, book, st in bad]
    for (fa, _, a, _, amax), (fb, _, b, bmin, _) in zip(ranges, ranges[1:]):
        if fa == fb == "CLOSED" and amax >= bmin:
            out.append(f"{a} と {b} の番号の範囲が重なる (LH-{amax} ≥ LH-{bmin})")
    # REMAINING の家族は片側だけ: 前の冊の行は、その頭の境「LH-<n> から後は …」より小さい (後の冊に下限は無い)
    for (_, a, nums, edges), (_, b, _, _) in zip(remaining, remaining[1:]):
        named = sorted({int(x) for x, book in edges if book == b})
        edge = named[0] if len(named) == 1 else None
        if not named:
            out.append(f"{a} の頭に、続きの冊 {b} を名指す境の行「LH-<n> から後は … `{base}-{b}.md`」が無い")
        elif edge is None:
            out.append(f"{a} の頭に、続きの冊 {b} への境の行が {len(named)} つ在り番号が違う ({'・'.join(f'LH-{x}' for x in named)})。1 つにする")
        elif [x for x in nums if x >= edge]:
            over = "・".join(f"LH-{x}" for x in sorted(x for x in nums if x >= edge))
            out.append(f"{a} の境 (LH-{edge} から後は次の冊) を越える行: {over} (→ {remaining[-1][1]} へ)")
    return out


def rows(text: str) -> list[dict[str, str]]:
    out = []
    for line in text.splitlines():
        if not re.match(r"^\| LH-\d+ \|", line):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split(" | ")]
        if len(cells) != len(COLUMNS):
            out.append({"LH": cells[0], "_bad": f"列の数 {len(cells)} (期待 {len(COLUMNS)})"})
            continue
        out.append(dict(zip(COLUMNS, cells)))
    return out


def state_ok(state: str) -> bool:
    r"""状態の語が 4 つの形のどれかか。閉じた行の後ろは「・T<n>」「・N.M 草案」、または議題 142 (d) の「・N.M 草案・§<試作の節> / T<n>」
    (1.7 草案で閉じた行・閉じ方の語を残し、議題の番号は案の欄へ・2026-12-22)。1.6 で閉じた行の既存の形はそのまま通す。

    >>> [state_ok(x) for x in ("閉じた（効果が 1 つに決まる・1.7 草案・§292 / T458）", "閉じた（受け皿・法源で確かめた・1.7 草案・§12 / T3a）",
    ...                        "閉じた（効果が 1 つに決まる・1.6 草案）", "閉じた（効果が 1 つに決まる・T189）", "閉じた（効果が 1 つに決まる）")]
    [True, True, True, True, True]
    >>> [state_ok(x) for x in ("閉じた（議題 141・1.7 草案・§292 / T458）", "閉じた（効果が 1 つに決まる・1.7 草案・§292）",
    ...                        "閉じた（効果が 1 つに決まる・§292 / T458）", "閉じた（効果が 1 つに決まる・1.7 草案・T458・§292）")]
    [False, False, False, False]
    """
    return bool(STATE.match(state))


def problems(text: str, clauses: dict[str, str], trial_text: str, root: Path, agendas: set[str] | None = None) -> list[str]:
    errs = []
    agendas = agendas if agendas is not None else agenda_numbers(root / "LICENSES")
    trials = set(re.findall(r"\bT(\d+)", trial_text))
    for r in rows(text):
        lh = r["LH"]
        if "_bad" in r:
            errs.append(f"{lh}: {r['_bad']}")
            continue
        m = STATE.match(r["状態"])
        if not m:
            errs.append(f"{lh}: 状態の語が 4 つの形に無い: {r['状態'][:40]!r}")
            continue
        if m.group(1) == "政策で残す":
            ag = re.findall(r"議題 (\d+)", r["状態"])
            if not ag or not all(a in agendas for a in ag):
                errs.append(f"{lh}: 政策で残す行が合議の記録に在る議題の番号を名指さない ({ag or 'なし'})")
        if m.group(1) == "語で閉じない":
            src = re.findall(r"rounds/[\w./-]+", r["一次の法源"])
            if not src or not all((root / "LICENSES" / s.rstrip(".")).exists() for s in src):
                errs.append(f"{lh}: 語で閉じない (法の限りが残る) 行の一次の法源の欄が rounds/ の在る写しを名指さない")
        if m.group(2) == "受け皿・法源で確かめた":
            src = re.findall(r"rounds/[\w./-]+", r["一次の法源"])
            if not src or not all((root / "LICENSES" / s.rstrip(".")).exists() for s in src):
                errs.append(f"{lh}: 法源で閉じたのに一次の法源の欄が rounds/ の在る写しを名指さない")
        # 閉じた行が名指す試作だけを照らす (案の欄は、これから出す試作を先に名指してよい)
        for t in re.findall(r"\bT(\d+)", r["状態"]):
            if t not in trials:
                errs.append(f"{lh}: 試作 T{t} が試作の冊に無い")
        for sec, letter in re.findall(r"(?<![\d.-])(\d+\.\d+)(?:\(([a-z])\))?(?![\d-])", r["条"]):
            if sec not in clauses:
                errs.append(f"{lh}: 条 {sec} が草案に無い")
            elif letter and f"({letter})" not in clauses[sec]:
                errs.append(f"{lh}: {sec}({letter}) の ({letter}) が草案のその条に無い")
    return errs


def agenda_numbers(licenses: Path) -> set[str]:
    """合議の記録 (ACD-*-CHANGELIST*.md の「| 日付 | N. …」の行) に在る議題の番号。"""
    return {m for p in licenses.glob("ACD-*-CHANGELIST*.md")
            for m in re.findall(r"(?m)^\| \d{4}-\d{2}-\d{2} \| (\d+)′*\. ", p.read_text(encoding="utf-8"))}


# 効果を法に預けた語 (L4 の覆いの照らし・2026-12-05): この語を持つ条は、法域で効かない所が無いかを台帳の L4 の行で読んでいるはず。
#   定義の条 (第 1 節) は語の意味を決めるだけなので数えない
LAW_WORDS = re.compile(r"\b(?:to the (?:fullest|maximum|greatest) extent (?:the law|permitted)|so far as the law|where the law|the law (?:of|does not|permits|requires)|"
                       r"applicable law|cannot be (?:waived|excluded)|statut\w+|mandatory|non-waivable|waiv\w+|irrevocab\w+|liab\w+)", re.I)


# 「案」の欄の頭の「<持ち場>へ」に加え、欄の途中の「**次の手（議題 92）**: <持ち場>へ」も読む (2026-12-05・ドシエの頼み:
#   頭だけを読んでいたので、途中に次の手を書いた 6 行 —— LH-17・21・25・46・52・54 —— を「次の手が無い」と数えた)
NEXT_STEP = re.compile(r"\bT\d+|(?:^|次の手[^:：|]{0,20}[:：]\**\s*)(?:本文|採掘|ドシエ|統合|機械層)へ")


def no_next_step(text: str) -> list[str]:
    """開いている行のうち、「案」の欄が試作の番号 (T<n>) も持ち場 (「本文へ」ほか) も持たない行 —— 黙って開いたまま残る候補 (議題 92・2026-12-05)。"""
    return [r["LH"] for r in rows(text) if "_bad" not in r and r["状態"].startswith("開いている") and not NEXT_STEP.search(r["案"])]


def closed_basis_missing(text: str, clauses: dict[str, str]) -> list[str]:
    """「閉じた（効果が 1 つに決まる…）」の行の「案」の欄の引用 (*"…"*) が、いまの草案の本文に在るか (議題 92・ドシエの条件 (b))。
    採用で語が動くと、閉じた根拠の語が草案から消えても行は「閉じた」のまま残る (T202 で 6.5 が動いた型)。省略の … で割った 3 語以上の断片を
    空白を均して当てる。法源で閉じた行は草案の語を根拠にしないので見ない。"""
    flat = " ".join(" ".join(clauses.values()).split())
    out = []
    for r in rows(text):
        if "_bad" in r or not r["状態"].startswith("閉じた（効果が 1 つに決まる"):
            continue
        # 「**根拠**:」の印が在れば、その後の引用だけが閉じた根拠 (議題 92 の (b)・2026-12-09): 読み手の案で採らなかった形の引用を
        #   外れと数えない。印の無い行は全部の引用を照らす (移る期間に黙らない)。引用の中の \" (1.12 の \"Use\") で切れない
        cell = r["案"]
        mark = re.search(r"\*\*根拠\*\*\s*[:：]|根拠\s*[:：]", cell)
        cell = cell[mark.end():] if mark else cell
        quoted = False
        for q in (x.replace('\\"', '"') for x in re.findall(r'\*"((?:[^"\\]|\\.){12,}?)"\*', cell)):
            frags = [" ".join(f.split()) for f in re.split(r"\s*(?:…|\.\.\.)\s*", q) if len(f.split()) >= 3]
            if frags and not all(f in flat for f in frags):
                out.append(f"{r['LH']}: *{q[:60]}*")
            if frags:
                quoted = True
        # 照らす引用が 1 つも無い閉じた行は、外れが無いのでなく照らせない (2026-12-17・採掘の指摘: LH-55 の案は
        #   「—（2.7 の語で効果が 1 つに決まる）」だけで、2.7 が動いても黙って閉じたまま残った・安全網の規律 (3))
        if not quoted:
            out.append(f"{r['LH']}: *（案の欄に照らせる根拠の引用が無い —— **根拠**: の後に草案の語を 3 語以上引く）*")
    return out


def closed_basis_missing_frags(text: str, clauses: dict[str, str]) -> list[tuple[str, list[str]]]:
    """closed_basis_missing と同じ照らしで、外れた行ごとに (LH, 草案に無い断片の全部) を返す (切らない・2026-12-13: list_open_items が
    「消えた commit」を引用の全体で辿るため —— 頭の 3 語で辿ると、頭が今も在る引用の消えた所を取り違えた)。"""
    flat = " ".join(" ".join(clauses.values()).split())
    out = []
    for r in rows(text):
        if "_bad" in r or not r["状態"].startswith("閉じた（効果が 1 つに決まる"):
            continue
        cell = r["案"]
        mark = re.search(r"\*\*根拠\*\*\s*[:：]|根拠\s*[:：]", cell)
        cell = cell[mark.end():] if mark else cell
        miss = []
        for q in (x.replace('\\"', '"') for x in re.findall(r'\*"((?:[^"\\]|\\.){12,}?)"\*', cell)):
            frags = [" ".join(f.split()) for f in re.split(r"\s*(?:…|\.\.\.)\s*", q) if len(f.split()) >= 3]
            miss += [f for f in frags if f not in flat]
        if miss:
            out.append((r["LH"], miss))
    return out


def rows_by_reading(text: str) -> tuple[dict[str, int], list[str]]:
    """読みごとの新しい行の数 (議題 92 の (3)): 発見元の欄の最も早い日付で行を数える。日付の無い行は名指す (読みの日付と席を書けば数えられる)。
    「潰し尽くした」は、同じ型の読み手の 2 回続けての読みで新しい HIGH・MEDIUM の行が 0 —— その日付の行の数がこの数え。"""
    from collections import Counter
    c, nodate = Counter(), []
    for r in rows(text):
        if "_bad" in r:
            continue
        ds = re.findall(r"20\d\d-\d\d-\d\d", r["発見元"])
        if ds:
            c[min(ds)] += 1
        else:
            nodate.append(r["LH"])
    return dict(sorted(c.items())), nodate


# 読みの回 (2026-12-05・ドシエの頼み・議題 92 の (3)): 発見元の欄の「N 回目・YYYY-MM-DD」(ドシエが揃えた書き方)。
#   行の回は、その形の最も早い回 (前の回で見つけた行を後の回で見つけ直しても、後の回の新しい行に数えない)。
#   「LH-8 の 1 回目（…）から分けた・2 回目・…」の行は、分けた回 (2 回目) の新しい行。重さは欄の（HIGH）（MEDIUM）（LOW）の最も重いもの
ROUND = re.compile(r"(\d+) 回目・(20\d\d-\d\d-\d\d)")
SEVERITY = ("HIGH", "MEDIUM", "LOW")


def rows_by_round(text: str) -> tuple[dict[int, dict[str, int]], list[str]]:
    """{回: {"行": n, "HIGH": a, "MEDIUM": b, "LOW": c, "重さ無し": d}} と、回の書き方の無い行。"""
    out: dict[int, dict[str, int]] = {}
    none = []
    for r in rows(text):
        if "_bad" in r:
            continue
        rs = [int(m.group(1)) for m in ROUND.finditer(r["発見元"])]
        if not rs:
            none.append(r["LH"])
            continue
        sev = next((s for s in SEVERITY if f"（{s}）" in r["発見元"]), "重さ無し")
        d = out.setdefault(min(rs), {"行": 0, "HIGH": 0, "MEDIUM": 0, "LOW": 0, "重さ無し": 0})
        d["行"] += 1
        d[sev] += 1
    return dict(sorted(out.items())), none


def exhausted(by_round: dict[int, dict[str, int]]) -> bool:
    """議題 92 (3): 同じ型の読み手の 2 回続けての読みで、新しい HIGH・MEDIUM の行が 0 (最後の 2 回とも)。回が 2 つに満たなければ偽。"""
    last = [by_round[k] for k in sorted(by_round)[-2:]]
    return len(last) == 2 and all(d["HIGH"] + d["MEDIUM"] == 0 for d in last)


# 読みの回の表 (議題 98・2026-12-08): 新しい行が 0 の回は台帳に行が残らないので、回そのものを表に置く。どの行がその回の新しい行かは
#   ドシエの判断 (1 回目の行から分けた行・読みの回の外の行を数えない) で、発見元の書き方からは決まらない —— 判断は表に、照らしは道具に。列は
#   | N 回目 | 日付 | 草案の sha (区切り線より下の本文の SHA-256 の頭)・語数 | 読み手 | 新しい HIGH の行 | 新しい MEDIUM の行 | 数えない行 (理由) | 写しで確かめた日 |
#   LH の列は「LH-67, LH-68」「LH-66・69・70」「LH-82〜85」の形。括弧の中 (理由) の LH は数えない。空は — か空欄
# sha の欄は注を許す (欄の中の「<sha>・N 語」を探す・2026-12-08: ドシエが「（区切り線より下・main 67faf43d）」の注を足し、表を 0 行と読んだ)
ROUND_ROW = re.compile(r"(?m)^\|\s*(\d+) 回目\s*\|\s*(\d{4}-\d{2}-\d{2})\s*\|[^|]*?([0-9a-f]{8,64})・([\d,]+) 語[^|]*\|([^|]*)\|"
                       r"([^|]*)\|([^|]*)\|([^|]*)\|[ \t]*([^|\n]*?)[ \t]*\|[ \t]*$")
ROUND_LIKE = re.compile(r"(?m)^\|\s*\d+ 回目\s*\|.*$")

LH_NOTE = re.compile(r"（[^）]*）|\([^)]*\)")
LH_LIST = re.compile(r"LH-(\d+)((?:\s*[・,、]\s*(?:LH-)?\d+|\s*[〜~-]\s*\d+)*)")


def lh_ids(cell: str) -> list[int]:
    """表の LH の列の番号 (括弧の中は除く)。

    >>> lh_ids("LH-66・69・70・77（1 回目の LH-8・14・6 から分けた）・LH-82〜85（読みの回の外）")
    [66, 69, 70, 77, 82, 83, 84, 85]
    >>> lh_ids("LH-67, LH-68")
    [67, 68]
    >>> lh_ids("—")
    []
    """
    flat = LH_NOTE.sub(" ", cell)
    out: list[int] = []
    for m in LH_LIST.finditer(flat):
        cur = int(m.group(1))
        out.append(cur)
        for sep, n in re.findall(r"\s*([・,、〜~-])\s*(?:LH-)?(\d+)", m.group(2)):
            n = int(n)
            out += list(range(cur + 1, n + 1)) if sep in "〜~-" else [n]
            cur = n
    return out


def finding_cell_problems(text: str) -> list[str]:
    """新しい行の 2 列だけを全体で照合する。数えない行の理由は自由記述のまま。"""
    problems = []
    for m in ROUND_ROW.finditer(text):
        for label, cell in (("HIGH", m[6]), ("MEDIUM", m[7])):
            if cell.strip() in ("", "—"):
                continue
            if not LH_LIST.fullmatch(LH_NOTE.sub(" ", cell).strip()):
                problems.append(f"読みの回 {m[1]} 回目の {label} 欄を読めない（LH-番号の列挙、0 件なら — か空欄）")
    return problems


def round_table(text: str) -> list[dict]:
    """表の行 [{n, date, sha, words, readers, high, medium, skip, confirmed}] (回の順・high / medium / skip は LH の番号の list)。"""
    out = [{"n": int(m.group(1)), "date": m.group(2), "sha": m.group(3), "words": int(m.group(4).replace(",", "")),
            "readers": m.group(5).strip(), "high": lh_ids(m.group(6)), "medium": lh_ids(m.group(7)), "skip": lh_ids(m.group(8)),
            "confirmed": m.group(9) if re.fullmatch(r"\d{4}-\d{2}-\d{2}", m.group(9)) else ""} for m in ROUND_ROW.finditer(text)]
    return sorted(out, key=lambda r: r["n"])


FIRST_STAGE = r"(?:LH-\d+ の .*?から分けた(?:（[^）]*）)?・)?{n} 回目・"


def duplicate_rounds(table: list[dict]) -> list[int]:
    """確認日や本文の違いにかかわらず、冊をまたいで同じ回を二度数えない。"""
    return [n for n, count in Counter(r["n"] for r in table).items() if count > 1]


def round_table_problems(text: str) -> list[str]:
    """表の LH が台帳に在るか・同じ LH が 2 つの回の新しい行に無いか (BLOCKING の材料)。"""
    have = {int(r["LH"].split("-")[1]) for r in rows(text) if "_bad" not in r}
    out, seen = finding_cell_problems(text), {}
    # 読めない表の行と、表の無い台帳 (無いと黙らない・安全網の規律 (3)・2026-12-08 ドシエの問い)
    parsed = {m.start() for m in ROUND_ROW.finditer(text)}
    out += [f"読みの回の表の行が読めない (列の数・sha・語数の形): {m.group(0)[:80]}" for m in ROUND_LIKE.finditer(text)
            if m.start() not in parsed]
    table = round_table(text)
    out += [f"{n} 回目が複数行ある" for n in duplicate_rounds(table)]
    if not table and any(re.match(r"(?:LH-\d+ の .*?から分けた(?:（[^）]*）)?・)?\d+ 回目・", r["発見元"])
                         for r in rows(text) if "_bad" not in r):
        out.append("台帳に読みの回の行 (発見元が「N 回目・」) が在るのに、読みの回の表が無い (議題 98)")
    for r in table:
        for col in ("high", "medium", "skip"):
            for x in r[col]:
                if x not in have:
                    out.append(f"読みの回 {r['n']} 回目の列の LH-{x} が台帳に無い")
        for x in r["high"] + r["medium"]:
            if x in seen and seen[x] != r["n"]:
                out.append(f"LH-{x} が {seen[x]} 回目と {r['n']} 回目の両方の新しい行に在る")
            seen.setdefault(x, r["n"])
    return out


def round_unlisted(text: str) -> list[str]:
    """発見元の最初の段がその回なのに、その回の 3 つの列のどれにも無い行 (ADVISORY・「数えない行」の列に理由を書けば消える)。"""
    out = []
    for r in round_table(text):
        listed = set(r["high"] + r["medium"] + r["skip"])
        stage = re.compile(FIRST_STAGE.format(n=r["n"]))
        out += [f"{x['LH']} ({r['n']} 回目)" for x in rows(text)
                if "_bad" not in x and stage.match(x["発見元"]) and int(x["LH"].split("-")[1]) not in listed]
    return out


def unobtainable_rows(text: str) -> list[str]:
    """一次の法源の欄が「写しが取れない」で始まる行 (議題 98 の条件 (d)・採掘): 法の層を写しで確かめられない行で、
    「潰し尽くした」の 0 の数に入れずに門の出力に件数を併記する。"""
    return [r["LH"] for r in rows(text) if "_bad" not in r and r["一次の法源"].startswith("写しが取れない")]


# 印の回の後に名前つきの sha を書ける (2026-12-15・統合の決め): raw-sha256 は区切り線より下の bytes (提出の添付の照らしと同じ・
#   submission_gate が渡す側)、body-sha256 は空白を畳む GATE-PIN の側 (記録として書く・照らしは raw だけ)。名前の無い古い形も読む
DISCLOSURE_READING = re.compile(r"<!--\s*DISCLOSURE-READING:\s*(\d+)((?:\s+[A-Za-z0-9-]+=[^\s>]*)*)\s*-->")
DISCLOSURE_KEYS = ("raw-sha256", "body-sha256")


def exhausted_status(text: str, body_sha: str | None = None) -> tuple[bool, str]:
    """議題 92 の「潰し尽くした」(議題 98 で提出の門の条件): 開いている行 0・写しで確かめた最後の 2 回が新しい HIGH・MEDIUM 0・
    (body_sha を渡せば) その 2 回が同じ本文 (区切り線より下の SHA-256) に当てたもの。理由の文も返す。

    2026-12-13 (オーナーの委任・ACD-1.6-CHANGELIST-2.md の「語数の上限と、上限に入らない隙の開示」節): 台帳に
    <!-- DISCLOSURE-READING: <回> --> が在れば、読みの回を止めて開示に切り替えた後の形で照らす —— 開いている行 0・印の回が
    表に在り写しで確かめ済みで最後の回・(body_sha を渡せば) その回の本文の sha が提出する本文と一致。その回の新しい行は
    本文を動かさず errata で開示する (状態は「残る」) ので、HIGH・MEDIUM の数は問わない。開いている行が残れば開示が終わっていない。"""
    _n, _closed, _left, open_ = ledger_counts(text)
    table = round_table(text)
    # 確認済みだけに絞る前に照らす。開示の回でも、同じ番号の先頭行だけを採らない。
    if duplicate_rounds(table):
        return False, "まだ（読みの回の番号が一意でない）"
    done = [r for r in table if r["confirmed"]]
    why = []
    if open_:
        why.append(f"開いている行 {open_}")
    why.extend(finding_cell_problems(text))
    found = DISCLOSURE_READING.findall(text)
    marks = [m for m, _attrs in found]
    if marks:
        n = int(marks[-1])
        attrs = dict(a.split("=", 1) for a in found[-1][1].split())
        unknown = sorted(set(attrs) - set(DISCLOSURE_KEYS))
        if unknown:  # 読めない名前は黙って捨てない (綴りの誤りで照らしが外れる)
            why.append(f"開示の読みの印に読めない名前: {unknown} (使えるのは {list(DISCLOSURE_KEYS)})")
        raw = attrs.get("raw-sha256", "")
        if raw and not re.fullmatch(r"[0-9a-f]{8,64}", raw):
            why.append(f"開示の読みの印の raw-sha256 が 8〜64 字の 16 進でない: {raw[:20]}")
        elif raw and body_sha and not body_sha.startswith(raw):
            why.append(f"開示の読みの印の raw-sha256 {raw[:8]} が提出する版の本文 (区切り線より下の bytes) {body_sha[:8]} と違う")
        hit = [r for r in table if r["n"] == n]
        if len(set(marks)) > 1:
            why.append(f"開示の読みの印が 2 つ以上: {sorted(set(marks))}")
        if not hit:
            why.append(f"開示の読みの印の {n} 回目が読みの回の表に無い")
        else:
            if not hit[0]["confirmed"]:
                why.append(f"開示の読み ({n} 回目) を写しで確かめた日が空")
            if table[-1]["n"] != n:
                why.append(f"開示の読み ({n} 回目) の後に読みの回が在る ({table[-1]['n']} 回目)")
            if body_sha and not body_sha.startswith(hit[0]["sha"]):
                why.append(f"開示の読み ({n} 回目) の本文の sha {hit[0]['sha'][:8]} が提出する版の本文 {body_sha[:8]} と違う")
        note = f"（開示の読み {n} 回目で照らす・写しが取れない行 {len(unobtainable_rows(text))}・0 の数に入れない）"
        return (not why), ("満たす" + note if not why else "まだ（" + "・".join(why) + "）" + note)
    last = done[-2:]
    if len(last) < 2:
        why.append(f"写しで確かめた読みの回が {len(last)} 回")
    elif any(r["high"] or r["medium"] for r in last):
        why.append("最後の 2 回に新しい HIGH・MEDIUM: " + " / ".join(f"{r['n']} 回目 {len(r['high'])}・{len(r['medium'])}" for r in last))
    if body_sha and last and any(not body_sha.startswith(r["sha"]) for r in last):
        why.append("最後の 2 回の本文の sha が提出する版の本文と違う: " + " / ".join(f"{r['n']} 回目 {r['sha'][:8]}" for r in last)
                   + f" ↔ {body_sha[:8]}")
    note = f"（写しが取れない行 {len(unobtainable_rows(text))}・0 の数に入れない）"
    return (not why), ("満たす" + note if not why else "まだ（" + "・".join(why) + "）" + note)


def uncovered_law_clauses(clauses: dict[str, str], text: str) -> list[str]:
    """法に預けた語を持つ条 (第 1 節を除く) のうち、台帳の型に L4 を持つ行の「条」の欄が覆わない条。"""
    cov = {c for r in rows(text) if "_bad" not in r and "L4" in r["型"] for c in re.findall(r"(?<![\d.])(\d+\.\d+)", r["条"])}
    return [k for k, v in clauses.items() if not k.startswith("1.") and LAW_WORDS.search(v) and k not in cov]


def summary(text: str) -> str:
    rs = [r for r in rows(text) if "_bad" not in r]
    st = Counter(("閉じた" if r["状態"].startswith("閉じた") else "残る（政策）" if r["状態"].startswith("残る（政策")
                  else "残る（語で閉じない）" if r["状態"].startswith("残る（語で") else "開いている") for r in rs)
    kinds = Counter(r["型"] for r in rs)
    return (f"{len(rs)} 行 —— 開いている {st['開いている']} / 閉じた {st['閉じた']} / 残る（政策で残す） {st['残る（政策）']} / "
            f"残る（語で閉じない） {st['残る（語で閉じない）']}（型: "
            + " / ".join(f"{k} {n}" for k, n in sorted(kinds.items())) + "）")


ENTRANCE = ("QUESTIONS-FOR-COUNSEL.md", "REVIEWERS.md", "READY-TO-SUBMIT.md")
_WORDS = {w: i for i, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen "
                                       "sixteen seventeen eighteen nineteen twenty".split())}
_NUM = r"(\d+|" + "|".join(_WORDS) + r")"
ENTRANCE_EN = re.compile(r"by its own count on (\d{4}-\d{2}-\d{2}) \(Check 504\) it has " + _NUM + r" rows: " + _NUM + r" closed, "
                         + _NUM + r" left as they are by a recorded decision or because the law decides, and " + _NUM + r" open")
ENTRANCE_JA = re.compile(r"(\d{4}-\d{2}-\d{2}) の台帳の数え〔Check 504〕: (\d+) 行 —— 閉じた (\d+)・残る (\d+)・開いている (\d+)")


def _n(s: str) -> int:
    return int(s) if s.isdigit() else _WORDS[s]


def ledger_counts(text: str) -> tuple[int, int, int, int]:
    """(行, 閉じた, 残る〔政策で残す + 語で閉じない〕, 開いている)。入口は残るを分けない (ドシエ・議題 82 の後)。"""
    rs = [r for r in rows(text) if "_bad" not in r]
    closed = sum(1 for r in rs if r["状態"].startswith("閉じた"))
    left = sum(1 for r in rs if r["状態"].startswith("残る"))
    return len(rs), closed, left, len(rs) - closed - left


def entrance_sites(root: Path, today: str | None = None) -> tuple[list[dict], list[str]]:
    """入口の 3 冊の台帳の数の文 (議題 82 の条件・2026-12-05) を、台帳の実測と照らす sites と問題。
    sites は sync_stated_counts の形 (path / line / abs / start / end / old / new / what)。数が 1 つでも変われば、日付をその日 (UTC) にする。
    問題: 台帳を名指すのに数の文が無い冊 / N = M + K + O でない文。"""
    import datetime
    L = root / "LICENSES"
    drafts = [p for p in L.glob("ACD-*-DRAFT.txt") if "HAS BEEN FROZEN" not in p.read_text(encoding="utf-8").split("\n", 1)[0]]
    if len(drafts) != 1:
        return [], []
    v = re.fullmatch(r"ACD-(\d+\.\d+)-DRAFT\.txt", drafts[0].name).group(1)
    led = ledger_path(L, v)
    if not led.exists():
        return [], []
    real = ledger_counts(ledger_text(L, v))  # 続きの冊 (閉じた行の冊など) も数える
    today = today or datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    sites, probs = [], []
    for name in ENTRANCE:
        p = L / name
        if not p.is_file():
            continue
        text = p.read_text(encoding="utf-8")
        ms = list(ENTRANCE_EN.finditer(text)) + list(ENTRANCE_JA.finditer(text))
        if not ms:
            if led.name in text:
                probs.append(f"{name}: 台帳 {led.name} を名指すのに、台帳の数の文 (Check 504 の数え) が無い")
            continue
        for m in ms:
            vals = [_n(m.group(i)) for i in range(2, 6)]
            if vals[0] != sum(vals[1:]):
                probs.append(f"{name}: 台帳の数の文の {vals[0]} 行が 閉じた {vals[1]} + 残る {vals[2]} + 開いている {vals[3]} と合わない")
            line = text[:m.start()].count("\n") + 1
            changed = list(vals) != list(real)
            for i, (old, new, w) in enumerate(zip(vals, real, ("行", "閉じた", "残る", "開いている")), start=2):
                sites.append({"path": p, "line": line, "abs": True, "start": m.start(i), "end": m.end(i), "old": m.group(i),
                              "new": str(new) if old != new else m.group(i), "what": f"{name} の台帳の数の {w}"})
            sites.append({"path": p, "line": line, "abs": True, "start": m.start(1), "end": m.end(1), "old": m.group(1),
                          "new": today if changed else m.group(1), "what": f"{name} の台帳の数の日付"})
    return sites, probs


def entrance_selftest_errors() -> list[str]:
    import tempfile
    errs = []
    head = "| LH | 型 | 条 | 隙 | 発見元 | 法域 | 一次の法源 | 案 | 状態 |\n|---|---|---|---|---|---|---|---|---|\n"
    led = head + "".join(f"| LH-{i} | L1 | 1.1 | x | y | 全般 | — | — | {s} |\n" for i, s in enumerate(
        ["開いている", "開いている", "閉じた（効果が 1 つに決まる）", "残る（政策で残す: x・議題 85）"], 1))
    with tempfile.TemporaryDirectory() as td:
        root = Path(td); L = root / "LICENSES"; L.mkdir()
        (L / "ACD-9.6-DRAFT.txt").write_text("draft\n", encoding="utf-8")
        (L / "ACD-9.6-LEGAL-HOLES.md").write_text(led, encoding="utf-8")
        (L / "REVIEWERS.md").write_text("by its own count on 2026-12-04 (Check 504) it has 4 rows: one closed, 1 left as they are by a "
                                        "recorded decision or because the law decides, and 2 open.\n", encoding="utf-8")
        (L / "READY-TO-SUBMIT.md").write_text("（2026-12-04 の台帳の数え〔Check 504〕: 5 行 —— 閉じた 1・残る 1・開いている 2）\n", encoding="utf-8")
        (L / "QUESTIONS-FOR-COUNSEL.md").write_text("See ACD-9.6-LEGAL-HOLES.md.\n", encoding="utf-8")
        sites, probs = entrance_sites(root, today="2026-12-31")
        diff = [(s["what"], s["old"], s["new"]) for s in sites if s["old"] != s["new"]]
        if any("REVIEWERS" in w for w, _o, _n in diff):
            errs.append(f"一致している英語の文 (one は 1) を書き換える: {diff}")
        if ("READY-TO-SUBMIT.md の台帳の数の 行", "5", "4") not in diff or ("READY-TO-SUBMIT.md の台帳の数の日付", "2026-12-04", "2026-12-31") not in diff:
            errs.append(f"違う数と日付を書き直さない: {diff}")
        if not any("QUESTIONS-FOR-COUNSEL.md" in x and "無い" in x for x in probs) or not any("READY" in x and "合わない" in x for x in probs):
            errs.append(f"文が無い冊と合計の合わない文を拾わない: {probs}")
    return errs


def advisory(root: Path) -> tuple[bool, str]:
    import sys
    sys.path.insert(0, str(root / ".github" / "scripts"))
    from moved_clauses import clauses
    L = root / "LICENSES"
    drafts = [p for p in L.glob("ACD-*-DRAFT.txt") if "HAS BEEN FROZEN" not in p.read_text(encoding="utf-8").split("\n", 1)[0]]
    if len(drafts) != 1:
        return True, "作業中の草案が 1 つに定まらない (照らさない)"
    v = re.fullmatch(r"ACD-(\d+\.\d+)-DRAFT\.txt", drafts[0].name).group(1)
    led = ledger_path(L, v)
    if not led.exists():
        return True, f"ACD-{v} の台帳 (LEGAL-HOLES) は置かれていない"
    vols = ledger_paths(L, v)
    text = ledger_text(L, v)
    trial = "\n".join(p.read_text(encoding="utf-8") for p in sorted(L.glob("ACD-*TRIAL*.md")))
    cl = clauses(drafts[0].read_text(encoding="utf-8"))
    errs = problems(text, cl, trial, root)
    errs += duplicate_rows(L, v)
    errs += [f"置き場所の違う行 {x}" for x in misplaced_rows(L, v)]  # 2026-12-13・4 冊への分冊
    errs += [f"閉じた根拠の引用が草案に無い {x}" for x in closed_basis_missing(text, cl)]
    noted, note_errs = ledger_notes(L, v)  # 続きの冊に置いた前の冊の行への注 (議題 154・2026-12-23)
    errs += note_errs
    unc = uncovered_law_clauses(cl, text)
    nxt = no_next_step(text)
    head = (f"ACD-{v} の台帳" + (f"（{len(vols)} 冊）" if len(vols) > 1 else "") + f": {summary(text)}・法に預けた条のうち L4 の行が覆わない条 {len(unc)}" + (f" {unc}" if unc else "")
            + f"・次の手の無い開いている行 {len(nxt)}" + (f" {nxt}" if nxt else ""))
    if noted:
        head += f"・続きの冊に注の在る行 {len(noted)} " + "・".join(f"LH-{n}" for n in noted)
    byday, nodate = rows_by_reading(text)
    head += "・読みごとの新しい行 " + " / ".join(f"{d}: {n}" for d, n in byday.items()) + f"（発見元に日付の無い行 {len(nodate)}）"
    errs += round_table_problems(text)
    byr, noround = rows_by_round(text)
    head += ("・読みの回ごとの新しい行 " + " / ".join(f"{k} 回目 {d['行']}（HIGH {d['HIGH']}・MEDIUM {d['MEDIUM']}・LOW {d['LOW']}）" for k, d in byr.items())
             + f"（回の書き方の無い行 {len(noround)}）・潰し尽くした（議題 92・98・読みの回の表）: " + exhausted_status(text)[1])
    unl = round_unlisted(text)
    if unl:
        head += f"・最初の段がその回なのに表の列に無い行 {len(unl)} {unl[:8]}（「数えない行」の列に理由を書けば消える・ADVISORY）"
    return (not errs, head + ("" if not errs else f" —— 照らしの外れ {len(errs)}: {errs[:6]}"))


def selftest_errors() -> list[str]:
    import tempfile
    head = "| LH | 型 | 条 | 隙 | 発見元 | 法域 | 一次の法源 | 案 | 状態 |\n|---|---|---|---|---|---|---|---|---|\n"
    ok = ("| LH-1 | L1 | 2.5(d) ↔ 6.1 | x | y | 全般 | — | T187 | 開いている |\n"
          "| LH-2 | L2 | 1.7 | x | y | 全般 | — | *\"a (d) b x x x x\"* T189 | 閉じた（効果が 1 つに決まる・T189） |\n"
          "| LH-3 | L4 | 2.7 | x | y | DE | rounds/law.txt | 本文へ | 閉じた（受け皿・法源で確かめた） |\n"
          "| LH-4 | L1 | 9.3 | x | y | 全般 | — | — | 開いている（起草の問い・欠陥ではない） |\n"
          "| LH-5 | L1 | 9.3 | x | y | 全般 | — | **根拠**: *\"a (d) b x x x x\"* | 閉じた（効果が 1 つに決まる） |\n"
          "| LH-6 | L1 | 9.3 | x | y | 全般 | — | — | 残る（政策で残す: 受け手の選択を残す・議題 85） |\n"
          "| LH-7 | L4 | 2.7 | x | y | DE | rounds/law.txt | — | 残る（語で閉じない: 人格権は放棄できない） |\n")
    cl = {"2.5": "a (d) b", "6.1": "x", "1.7": "x", "2.7": "x", "9.3": "x"}
    errs = []
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        (root / "LICENSES" / "rounds").mkdir(parents=True)
        (root / "LICENSES" / "rounds" / "law.txt").write_text("x", encoding="utf-8")
        if problems(head + ok, cl, "## T187\n## T189\n", root, {"85"}):
            errs.append(f"正しい行を外れと読んだ: {problems(head + ok, cl, '## T187 T189', root, {'85'})}")
        cases = {
            "状態の語": ok.replace("| 開いている |\n| LH-2", "| 開いた |\n| LH-2"),
            "法源の写し": ok.replace("rounds/law.txt", "—"),
            "試作の番号": ok.replace("決まる・T189）", "決まる・T999）"),
            "条の番号": ok.replace("| 1.7 |", "| 1.9 |"),
            "条の (x)": ok.replace("2.5(d)", "2.5(e)"),
            "括弧の無い残る": ok.replace("残る（政策で残す: 受け手の選択を残す・議題 85）", "残る"),
            "議題の無い政策": ok.replace("・議題 85）", "）"),
            "合議に無い議題": ok.replace("議題 85", "議題 999"),
            "法源の無い語で閉じない": ok.replace("| DE | rounds/law.txt | — | 残る", "| DE | — | — | 残る"),
        }
        for name, bad in cases.items():
            if not problems(head + bad, cl, "## T187\n## T189\n", root, {"85"}):
                errs.append(f"{name} の外れを拾わない")
    if uncovered_law_clauses({"2.7": "to the fullest extent the law permits", "9.3": "statutory waiver", "1.5": "waives"}, head + ok) != ["9.3"]:
        errs.append("L4 の覆いの照らし")
    if closed_basis_missing(head + ok.replace('| *"a (d) b x x x x"* T189 | 閉じた（効果が 1 つに決まる・T189） |', '| *"the licence arises when"* T189 | 閉じた（効果が 1 つに決まる・T189） |'),
                            {"1.7": "the licence arises when applied", "9.3": "a (d) b x x x x"}) != [] or not closed_basis_missing(
            head + ok.replace('| *"a (d) b x x x x"* T189 | 閉じた（効果が 1 つに決まる・T189） |', '| *"words that left the draft"* T189 | 閉じた（効果が 1 つに決まる・T189） |'), cl):
        errs.append("閉じた根拠の引用の照らし")
    if [x.split(":")[0] for x in closed_basis_missing(head + ok.replace('*"a (d) b x x x x"* T189', "— T189"), cl)] != ["LH-2"]:
        errs.append("照らせる引用の無い閉じた行を黙って通す (LH-55 の型)")
    marked = head + ('| LH-9 | L1 | 1.7 | x | y | 全般 | — | 読み手の案 *"words never adopted by the draft"*（採らない）。**根拠**: '
                     '*"the \\"licence\\" arises when"* | 閉じた（効果が 1 つに決まる） |\n')
    if closed_basis_missing(marked, {"1.7": 'the "licence" arises when applied'}) \
            or not closed_basis_missing(marked.replace("**根拠**: ", ""), {"1.7": 'the "licence" arises when applied'}):
        errs.append("「根拠:」の印の後の引用だけを照らす・引用の中の \\\" で切れない")
    if rows_by_reading(head + ok.replace("| y | 全般 | — | T187 |", "| 席 2（2026-12-04） | 全般 | — | T187 |", 1))[0] != {"2026-12-04": 1}:
        errs.append("読みごとの新しい行の数え")
    if no_next_step(head + ok) != ["LH-4"]:  # LH-1 は T187・LH-4 は「—」(開いている・起草の問い)
        errs.append(f"次の手の無い開いている行: {no_next_step(head + ok)}")
    mid = ok.replace("| — | 開いている（起草の問い・欠陥ではない） |", "| 読みの結び。**次の手（議題 92）**: 統合へ（合議） | 開いている（起草の問い・欠陥ではない） |")
    if no_next_step(head + mid) != []:
        errs.append(f"欄の途中の「次の手: <持ち場>へ」を読まない: {no_next_step(head + mid)}")
    rd = (ok.replace("| y | 全般 | — | T187 |", "| 2 回目・2026-12-05・席 1 4（HIGH）・席 2 M7（MEDIUM） | 全般 | — | T187 |", 1)
            .replace("| y | DE | rounds/law.txt | 本文へ |", "| LH-1 の 1 回目（2026-12-04）から分けた・2 回目・2026-12-05・席 4 M2（MEDIUM） | DE | rounds/law.txt | 本文へ |", 1)
            .replace("| y | 全般 | — | — | 開いている（起草の問い", "| 1 回目・2026-12-04・席 2 L3（LOW）・2 回目・2026-12-05・席 1 9（HIGH） | 全般 | — | — | 開いている（起草の問い", 1))
    byr, nor = rows_by_round(head + rd)
    if (byr.get(2, {}).get("行"), byr.get(2, {}).get("HIGH"), byr.get(2, {}).get("MEDIUM"), byr.get(1, {}).get("行"), len(nor)) != (2, 1, 1, 1, 4):
        errs.append(f"読みの回ごとの数え (最も早い回・分けた行・重さ): {byr} / 回の無い行 {nor}")
    if exhausted(byr) or not exhausted({1: {"HIGH": 0, "MEDIUM": 0}, 2: {"HIGH": 0, "MEDIUM": 0}}) or exhausted({2: {"HIGH": 0, "MEDIUM": 0}}):
        errs.append("2 回続けて新しい HIGH・MEDIUM 0 の判定")
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        L = Path(td)
        (L / "ACD-9.6-LEGAL-HOLES.md").write_text(head + ok, encoding="utf-8")
        (L / "ACD-9.6-LEGAL-HOLES-CLOSED.md").write_text(head + "| LH-9 | L1 | 9.3 | x | y | 全般 | — | — | 閉じた（効果が 1 つに決まる） |\n", encoding="utf-8")
        if ledger_counts(ledger_text(L, "9.6")) != (8, 4, 2, 2) or duplicate_rows(L, "9.6"):
            errs.append(f"続きの冊を数えない: {ledger_counts(ledger_text(L, '9.6'))}")
        (L / "ACD-9.6-LEGAL-HOLES-CLOSED.md").write_text(head + "| LH-5 | L1 | 9.3 | x | y | 全般 | — | — | 閉じた（効果が 1 つに決まる） |\n", encoding="utf-8")
        if not duplicate_rows(L, "9.6"):
            errs.append("2 冊に在る同じ LH の番号を拾わない")
    tab = ("| 1 回目 | 2026-12-04 | aaaaaaaa・3,000 語 | 3 席 | LH-4 | — | — | 2026-12-04 |\n"
           "| 2 回目 | 2026-12-05 | bbbbbbbb・4,071 語 | 5 席 | LH-1 | — | LH-3（LH-1 の 1 回目から分けた） | 2026-12-05 |\n")
    led = head + tab + rd
    if round_table_problems(led) or round_unlisted(led):
        errs.append(f"読みの回の表の照らし: {round_table_problems(led)} / {round_unlisted(led)}")
    noted = led.replace("| aaaaaaaa・3,000 語 |", "| aaaaaaaa・3,000 語（読み手に渡した形・main 0a116401e） |")
    if len(round_table(noted)) != 2 or round_table_problems(noted):
        errs.append("sha の欄の注を許さない")
    # 番号が取れない欄を「新しい行 0」と扱わない。開示の読みでも壊れた列挙は止める。
    empty = ("| 1 回目 | 2026-12-04 | aaaaaaaa・3,000 語 | 5 席 | — | — | — | 2026-12-04 |\n"
             "| 2 回目 | 2026-12-05 | aaaaaaaa・3,000 語 | 5 席 | — |  | — | 2026-12-05 |\n")
    broken = [empty.replace("| — |  |", cell) for cell in ("| LH–1 |  |", "| — | 確認中 |", "| LH-1, LH–2 |  |")]
    missed = any(not any("欄を読めない" in x for x in round_table_problems(t))
                 or exhausted_status(t)[0] or exhausted_status(t + "<!-- DISCLOSURE-READING: 2 -->")[0]
                 for t in broken)
    if not exhausted_status(empty)[0] or missed \
            or not any("読めない" in x for x in round_table_problems(led.replace("| aaaaaaaa・3,000 語 |", "| aaaaaaaa |"))) \
            or not any("表が無い" in x for x in round_table_problems(head + rd)):
        errs.append("読めない HIGH・MEDIUM 欄や表の行・表の無い台帳を黙って通す")
    if not round_table_problems(led.replace("| LH-4 | — | — |", "| LH-4, LH-99 | — | — |")) \
            or not round_table_problems(led.replace("| LH-4 | — | — |", "| LH-1 | — | — |")):
        errs.append("表の LH が台帳に無い・2 つの回に在る、を拾わない")
    if round_unlisted(led.replace("| LH-3（LH-1 の 1 回目から分けた） |", "| — |")) != ["LH-3 (2 回目)"]:
        errs.append(f"最初の段がその回なのに列に無い行: {round_unlisted(led.replace('| LH-3（LH-1 の 1 回目から分けた） |', '| — |'))}")
    closed = led.replace("| 開いている |", "| 閉じた（効果が 1 つに決まる） |").replace("| 開いている（起草の問い・欠陥ではない） |", "| 閉じた（効果が 1 つに決まる） |")
    zero = (closed + "| 3 回目 | 2026-12-09 | cccccccc・4,700 語 | 5 席 | — | — | — | 2026-12-09 |\n"
            "| 4 回目 | 2026-12-10 | cccccccc・4,700 語 | 5 席 | — | — | — | 2026-12-10 |\n")
    if unobtainable_rows(head + ok.replace("| DE | rounds/law.txt | 本文へ |", "| DE | 写しが取れない（官報が有料） | 本文へ |")) != ["LH-3"]:
        errs.append("写しが取れない行の数え")
    repeated = zero.replace("| 4 回目 |", "| 3 回目 |")
    if not exhausted_status(zero, "cccccccc" + "0" * 56)[0] or exhausted_status(zero, "dddddddd" + "0" * 56)[0] \
            or exhausted_status(zero.replace("| — | — | — | 2026-12-10 |", "| — | — | — |  |"))[0] or exhausted_status(led)[0] \
            or not round_table_problems(repeated) or exhausted_status(repeated, "c" * 64)[0]:
        errs.append("潰し尽くしたの判定 (最後の異なる 2 回・sha・確かめた日・開いている行)")
    # 開示の読みの印 (2026-12-13): 最後の回が新しい HIGH を出していても、開いている行 0 なら印の回で満たす。印の回の後に回が在る・
    # sha が違う・確かめた日が空・開いている行が在る・印の回が表に無い、のどれでも満たさない
    disc = (closed + "| 3 回目 | 2026-12-09 | cccccccc・4,700 語 | 5 席 | LH-4 | — | — | 2026-12-09 |\n"
            "<!-- DISCLOSURE-READING: 3 -->\n").replace("| 1 回目 | 2026-12-04 | aaaaaaaa・3,000 語 | 3 席 | LH-4 |", "| 1 回目 | 2026-12-04 | aaaaaaaa・3,000 語 | 3 席 | — |")
    conflict = disc + "| 3 回目 | 2026-12-09 | dddddddd・4,700 語 | 5 席 | — | — | — |  |\n"
    if not exhausted_status(disc, "cccccccc" + "0" * 56)[0] or exhausted_status(disc, "dddddddd" + "0" * 56)[0] \
            or exhausted_status(disc.replace("| LH-4 | — | — | 2026-12-09 |", "| LH-4 | — | — |  |"))[0] \
            or exhausted_status(conflict, "c" * 64)[0] \
            or exhausted_status(disc.replace("DISCLOSURE-READING: 3", "DISCLOSURE-READING: 2"))[0] \
            or exhausted_status(disc.replace("DISCLOSURE-READING: 3", "DISCLOSURE-READING: 9"))[0] \
            or exhausted_status(led + "<!-- DISCLOSURE-READING: 2 -->\n")[0] \
            or exhausted_status(disc.replace("| 閉じた（効果が 1 つに決まる） |", "| 開いている |", 1))[0]:
        errs.append("開示の読みの印の判定 (印の回・最後の回・sha・確かめた日・開いている行)")
    # 名前つきの sha (2026-12-15): raw-sha256 は提出の本文と照らし、body-sha256 は照らさない (記録)。読めない名前・形の崩れた raw は止める
    named = lambda attrs: disc.replace("<!-- DISCLOSURE-READING: 3 -->", f"<!-- DISCLOSURE-READING: 3 {attrs} -->")
    good = "cccccccc" + "0" * 56
    if not exhausted_status(named("raw-sha256=cccccccc0000 body-sha256=eeeeeeee"), good)[0] \
            or exhausted_status(named("raw-sha256=dddddddd body-sha256=eeeeeeee"), good)[0] \
            or exhausted_status(named("raw-sha=cccccccc"), good)[0] \
            or exhausted_status(named("raw-sha256=zz"), good)[0]:
        errs.append("開示の読みの印の名前つきの sha (raw で照らす・body は照らさない・読めない名前と崩れた形で止める)")
    if summary(head + ok) != "7 行 —— 開いている 2 / 閉じた 3 / 残る（政策で残す） 1 / 残る（語で閉じない） 1（型: L1 4 / L2 1 / L4 2）":
        errs.append(f"数え: {summary(head + ok)}")
    errs += entrance_selftest_errors()  # 入口の数の文 (議題 82・2026-12-05)
    import doctest  # 冊ごとの置き場所 (misplaced_rows・2026-12-13) の doctest
    _f = doctest.DocTestRunner(verbose=False)
    for _t in doctest.DocTestFinder().find(misplaced_rows, "misplaced_rows", globs={"misplaced_rows": misplaced_rows, "Path": Path}):
        _f.run(_t, out=lambda s: None)
    if _f.failures:
        errs.append("misplaced_rows の doctest が外れた (冊ごとの置き場所)")
    _g = doctest.DocTestRunner(verbose=False)  # 状態の語の形 (議題 142 (d)・2026-12-22)
    for _t in doctest.DocTestFinder().find(state_ok, "state_ok", globs={"state_ok": state_ok}):
        _g.run(_t, out=lambda s: None)
    if _g.failures or not _g.tries:
        errs.append("state_ok の doctest が外れた (状態の語の形・1.7 草案・§N / TN)")
    _h = doctest.DocTestRunner(verbose=False)  # 続きの冊に置いた前の冊の行への注 (議題 154・2026-12-23)
    for _fn in (ledger_notes, note_mark):
        for _t in doctest.DocTestFinder().find(_fn, _fn.__name__, globs={_fn.__name__: _fn, "Path": Path}):
            _h.run(_t, out=lambda s: None)
    if _h.failures or _h.tries < 4:
        errs.append("ledger_notes / note_mark の doctest が外れた (続きの冊の注・議題 154)")
    return errs


if __name__ == "__main__":
    import sys
    if any(a in ("-h", "--help") for a in sys.argv[1:]):
        print(__doc__)
        sys.exit(0)
    if "--self-test" in sys.argv:
        e = selftest_errors()
        for x in e:
            print(x, file=sys.stderr)
        print(f"legal-holes self-test: {30 - len(e)} passed / 30")
        sys.exit(1 if e else 0)
    ok, msg = advisory(Path(__file__).resolve().parents[2])
    print(msg)
    sys.exit(0 if ok else 1)
