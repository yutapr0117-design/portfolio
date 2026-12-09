"""確定の日に、作業中の版の「もう 1 つの差の一覧」(CHANGES-ACD-<版>-FROM-<基準>.txt) を CHANGELIST の付録へ逐語で写し、file を pointer にする
(2026-12-04・議題 80 の条件・本文 → 機械層)。

**なぜ在るか**: 議題 80 (丙) で、1.0 からの差は CHANGES-ACD-1.6.txt (1.4 からの差) と別の file に置くと決めた。確定の道具は
CHANGES-ACD-<版>.txt を付録へ写して pointer にするが、2 つ目の file は知らないので、確定の日に作業中の一覧のまま残り、凍結した版の
記録から落ちる。版を決め打ちせず、CHANGES-ACD-<版>-FROM-*.txt の全部を同じ扱いにする。次版の 2 つ目の一覧は作らない (本文が決める)。
"""
from __future__ import annotations

import re
import textwrap
from pathlib import Path


def merged_lists(licenses: Path, v: str) -> list[Path]:
    """CHANGES-ACD-<版>.txt の案内の行が名指し、with_changes が草案ヘッダの元の位置へ差し戻す冊 (議題 93: FROM-<直前の確定版>)。
    確定の日には草案ヘッダの一部として付録の冊 (議題 91) に逐語で入るので、2 つ目以降の一覧の付録には数えず、凍結で pointer にする。"""
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from _lib_draft_counts import merged_from_names
    ch = licenses / f"CHANGES-ACD-{v}.txt"
    return [licenses / n for n in (merged_from_names(ch.read_text(encoding="utf-8")) if ch.exists() else []) if (licenses / n).exists()]


def extra_lists(licenses: Path, v: str) -> list[Path]:
    merged = {p.name for p in merged_lists(licenses, v)}
    return [p for p in sorted(licenses.glob(f"CHANGES-ACD-{v}-FROM-*.txt"))
            if re.fullmatch(rf"CHANGES-ACD-{re.escape(v)}-FROM-\d+\.\d+\.txt", p.name) and p.name not in merged]


def merged_pointer_mirror(name: str, v: str, date: str) -> str:
    """差し戻した冊を pointer にした後の mirror (参照先は草案ヘッダの逐語の付録の冊・議題 91 / 93)。"""
    f = appendix_volume_name(v)
    return (f"---\nfile: LICENSES/{name}\naudience: ai, human (新卒), 監査人, 第三者全般\nlast-updated: {date}\n"
            f"canonical-ref: LICENSES/{f}\n---\n\n# LICENSES/{name}\n\n"
            f"## What\n\nACD-{v} の確定 ({date}) で、この一覧が草案ヘッダの一部として `{f}` の付録へ逐語で保存されたことを知らせる pointer。\n\n"
            "## Why\n\n直前の確定版からの変更の一覧 (議題 93 で CHANGES から分けた冊) への参照を失わず、保存した一覧と次版の一覧を区別する。\n\n"
            f"## How\n\n確定時の逐語の一覧は `{f}` の付録を読む。\n\n"
            "## Constraints\n\nこの pointer に作業中の項を足さない。\n\n"
            "## Change impact\n\n次版で同じ分け方をするかは本文が決める。\n\n"
            "## Audience-specific notes\n\n- **監査人**: 付録の逐語を原本として読む。\n")


def merged_pointer_text(name: str, v: str, date: str) -> str:
    """差し戻す冊を確定の日に pointer にした本文 (その一覧は草案ヘッダの一部として付録の冊に在る)。"""
    import textwrap
    items = re.fullmatch(r"CHANGES-ACD-\d+\.\d+-ITEMS-(\d+\.\d+)\.txt", name)
    if items:  # 議題 107: 項 <x>-N の冊
        what, head = f"the items {items.group(1)}-N", f"ITEMS {items.group(1)}-N"
    else:
        base = re.fullmatch(r"CHANGES-ACD-\d+\.\d+-FROM-(\d+\.\d+)\.txt", name).group(1)
        what, head = f"the changes from ACD-{base}", f"CHANGES FROM ACD-{base}"
    body = (f"ACD-{v} was frozen on {date}. This list of {what} is kept word for word, as part of the draft header, "
            f"in the appendix of LICENSES/{appendix_volume_name(v)}.")
    return (f"ACD-{v} -- {head}. THIS LIST HAS BEEN FROZEN WITH ACD-{v}.\n\n"
            + textwrap.fill(body, width=78, initial_indent="  ", subsequent_indent="  ", break_on_hyphens=False, break_long_words=False) + "\n")


def _base(name: str) -> str:
    return re.fullmatch(r"CHANGES-ACD-\d+\.\d+-FROM-(\d+\.\d+)\.txt", name).group(1)


def appendix_file(v: str, name: str) -> str:
    """付録を置く別の冊の名。CHANGELIST に足すと確定の日に 1,000 行 (Check 365) を越えた (2026-12-04 の予行: 124 行の CHANGELIST に
    草案ヘッダ 500 行と 1.0 からの一覧 384 行で 1,010 行) ので、2 つ目以降の一覧の付録は file ごとに別の冊へ置く。"""
    return f"ACD-{v}-CHANGELIST-FROM-{_base(name)}.md"


def appendix_file_text(v: str, name: str, text: str, date: str) -> str:
    """別の冊の本文。見出し「## 付録: 確定時点の <file>（逐語）」の ``` の塊に、確定直前の全文を逐語で置く (470b が源に読む)。"""
    out = (f"---\nfile: LICENSES/{appendix_file(v, name)}\naudience: ai, human (提出者), 監査人, 第三者全般\nlast-updated: {date}\n"
           f"reachable-via: ACD-{v}-CHANGELIST.md\ncanonical-ref: LICENSES/ACD-{v}.txt / LICENSES/ACD-{_base(name)}.txt\n---\n\n"
           f"# ACD-{v} CHANGELIST —— ACD-{_base(name)} からの差の一覧（確定時点）\n\n"
           f"ACD-{v} は {date} に確定・凍結した。`{name}`（ACD-{_base(name)} からの差・議題 80）の確定直前の全文を、下の付録に逐語で置く。"
           f"ACD-{v} の直前の版からの差の一覧と確定時点の草案ヘッダは `ACD-{v}-CHANGELIST.md` の付録に在る。\n")
    return out + f"\n## 付録: 確定時点の {name}（逐語）\n\n```\n{text.rstrip()}\n```\n"


def changelist_note(v: str, names: list[str]) -> str:
    """CHANGELIST の末尾に足す、別の冊への案内の節 (見出しは「付録: 確定時点の」で始めない = 逐語の付録と数えない)。"""
    rows = "\n".join(f"- `{n}` → [`{appendix_file(v, n)}`]({appendix_file(v, n)})" for n in names)
    return f"\n\n## 付録の続き: 2 つ目以降の差の一覧\n\n確定時点の全文は、行数の上限のため別の冊に逐語で置いた。\n\n{rows}\n"


def pointer_text(name: str, v: str, date: str) -> str:
    base = _base(name)
    body = (f"ACD-{v} was frozen on {date}. This list of the differences from ACD-{base} is kept word for word in the appendix of "
            f"LICENSES/{appendix_file(v, name)}.")
    return (f"ACD-{v} -- DIFFERENCES FROM ACD-{base}. THIS LIST HAS BEEN FROZEN WITH ACD-{v}.\n\n"
            + textwrap.fill(body, width=78, initial_indent="  ", subsequent_indent="  ", break_on_hyphens=False, break_long_words=False) + "\n")


def pointer_mirror(name: str, v: str, date: str) -> str:
    """凍結した後の mirror (docs/files/LICENSES/<name>.md)。作業中の一覧の説明を pointer の説明に替える。"""
    return (f"---\nfile: LICENSES/{name}\naudience: ai, human (新卒), 監査人, 第三者全般\nlast-updated: {date}\n"
            f"canonical-ref: LICENSES/{appendix_file(v, name)}\n---\n\n# LICENSES/{name}\n\n"
            f"## What\n\nACD-{v} の確定 ({date}) で、この差の一覧が `{appendix_file(v, name)}` の付録へ逐語で保存されたことを知らせる pointer。\n\n"
            "## Why\n\n2 つ目の差の一覧 (議題 80) への参照を失わず、保存した一覧と次版の一覧を区別する。\n\n"
            f"## How\n\n確定時の逐語の一覧は `{appendix_file(v, name)}` の付録を読む。\n\n"
            "## Constraints\n\nこの pointer に作業中の項を足さない。\n\n"
            "## Change impact\n\n次版の 2 つ目の一覧を作るかは本文が決める (道具は作らない)。\n\n"
            "## Audience-specific notes\n\n- **監査人**: 付録の逐語を原本として読む。\n")


def appendix_file_mirror(v: str, name: str, date: str) -> str:
    f = appendix_file(v, name)
    return (f"---\nfile: LICENSES/{f}\naudience: ai, human (新卒), 監査人, 第三者全般\nlast-updated: {date}\n"
            f"canonical-ref: LICENSES/ACD-{v}-CHANGELIST.md / LICENSES/ACD-{v}.txt\n---\n\n# LICENSES/{f}\n\n"
            f"## What\n\nACD-{v} の確定 ({date}) の時点の `{name}`（ACD-{_base(name)} からの差の一覧）の逐語の保存先。\n\n"
            "## Why\n\n2 つ目の差の一覧 (議題 80) を凍結した版の記録に残す。CHANGELIST に足すと確定の日に 1,000 行を越えるので別の冊にした。\n\n"
            "## How\n\n付録の ``` の塊が確定直前の全文。Check 470b はこの塊を引用の照らしの源に読む。\n\n"
            "## Constraints\n\n付録の塊を書き換えない (確定時点の記録)。\n\n"
            "## Change impact\n\n付録の見出しの形を変えると 470b と確定の予行が読めなくなる。\n\n"
            "## Audience-specific notes\n\n- **監査人**: 凍結した版と 1.0 との差を、この付録の逐語で読む。\n")


def write_extras(licenses: Path, v: str, extras: dict[str, str], date: str, mirror_texts: dict[str, str]) -> None:
    """確定の日の書き込み: 別の冊 (付録)・pointer・両方の mirror を作る (mirror は mirror_texts へ足し、道具が書く)。"""
    for name, text in extras.items():
        (licenses / appendix_file(v, name)).write_text(appendix_file_text(v, name, text, date), encoding="utf-8")
        mirror_texts[appendix_file(v, name) + ".md"] = appendix_file_mirror(v, name, date)
        (licenses / name).write_text(pointer_text(name, v, date), encoding="utf-8")
        mirror_texts[name + ".md"] = pointer_mirror(name, v, date)


def index_rows(readme: str, v: str, names: list[str]) -> str:
    """LICENSES/README.md の表で「<版> の変更の記録」の行の直後に、別の冊の行を足す (Check 459: 索引に無い文書は到達できない)。"""
    anchor = f"| {v} の変更の記録 | [`ACD-{v}-CHANGELIST.md`](ACD-{v}-CHANGELIST.md) |\n"
    add = f"| {v} の確定時点の草案ヘッダ（逐語の付録・議題 91） | [`{appendix_volume_name(v)}`]({appendix_volume_name(v)}) |\n"
    add += "".join(f"| {v} の ACD-{_base(n)} からの差の一覧（確定時点・逐語） | [`{appendix_file(v, n)}`]({appendix_file(v, n)}) |\n" for n in names)
    return readme.replace(anchor, anchor + add, 1) if anchor in readme else readme


def appendix_volume_name(v: str) -> str:
    """確定時点の草案ヘッダ (変更の一覧を含む) の逐語の付録を置く冊 (議題 91・2026-12-05)。CHANGELIST に付録を足すと、1.6 の確定の日に
    1,052 行 (本体 255 + ヘッダ 49 + 一覧 736) で Check 365 に当たる見込みだった。付録の大きさを本体と切り離す。"""
    return f"ACD-{v}-CHANGELIST-APPENDIX.md"


def appendix_volume_text(v: str, appendix_body: str, date: str) -> str:
    """付録の冊の本文。appendix_body は prepare_version_freeze.appendix() が返す「## 付録: 確定時点の草案ヘッダ（逐語）」以下。"""
    return (f"---\nfile: LICENSES/{appendix_volume_name(v)}\naudience: ai, human (提出者), 監査人, 第三者全般\nlast-updated: {date}\n"
            f"reachable-via: ACD-{v}-CHANGELIST.md\ncanonical-ref: LICENSES/ACD-{v}.txt / LICENSES/ACD-{v}-CHANGELIST.md / LICENSES/FROZEN.md\n---\n\n"
            f"# ACD-{v} CHANGELIST —— 確定時点の草案ヘッダ（逐語の付録）\n\n"
            f"ACD-{v} は {date} に確定・凍結した。確定直前の草案の冒頭（英語の変更の一覧を含む）を、下の付録に 1 字も変えずに置く。"
            f"変更を採った理由と費用は `ACD-{v}-CHANGELIST.md`、この冊の byte は `FROZEN.md` の FREEZE-DATA が sha256 で固定する。\n\n"
            + appendix_body.lstrip("\n"))


def changelist_appendix_pointer(v: str) -> str:
    """CHANGELIST の末尾に足す、付録の冊への案内の節 (見出しは「付録: 確定時点の」で始めない = 逐語の付録と数えない)。"""
    f = appendix_volume_name(v)
    return f"\n\n## 付録の在りか\n\n確定時点の草案ヘッダ（英語の変更の一覧を含む）の逐語は、別の冊 [`{f}`]({f}) に置いた（議題 91）。\n"


def appendix_volume_mirror(v: str, date: str) -> str:
    f = appendix_volume_name(v)
    return (f"---\nfile: LICENSES/{f}\naudience: ai, human (新卒), 監査人, 第三者全般\nlast-updated: {date}\n"
            f"canonical-ref: LICENSES/ACD-{v}-CHANGELIST.md / LICENSES/ACD-{v}.txt / LICENSES/FROZEN.md\n---\n\n# LICENSES/{f}\n\n"
            f"## What\n\nACD-{v} の確定 ({date}) の時点の草案ヘッダ（英語の変更の一覧を含む）の逐語の保存先。凍結した本文の冒頭が名指す付録。\n\n"
            "## Why\n\nCHANGELIST の本体に付録を足すと確定の日に 1,000 行を越えるので、付録を別の冊にした（議題 91）。\n\n"
            "## How\n\n付録の ``` の塊が確定直前の全文。Check 470b はこの塊を引用の照らしの源に読む。確定の予行が塊と確定直前のヘッダの一致を照らす。\n\n"
            "## Constraints\n\nFREEZE-DATA が sha256 で固定する。書き換えない。\n\n"
            "## Change impact\n\n付録の見出しの形を変えると 470b と確定の予行が読めなくなる。\n\n"
            "## Audience-specific notes\n\n- **監査人**: 凍結した版の変更の一覧は、この付録の逐語で読む。\n")


def budget_with_volume(budget: str, v: str, lines: int) -> str:
    """file-size-budget の §2 表と BUDGET-DATA に付録の冊の行を足す (議題 91 の条件 5)。予算は 900 か、冊の行数を 100 へ切り上げた値の
    大きい方で、hard ceiling 未満の 999 で止める (Check 443)。凍結した冊は伸びず、365・454・443・52 は FREEZE-DATA の pin で外れる。"""
    import math
    f = f"LICENSES/{appendix_volume_name(v)}"
    if f in budget:
        return budget
    cap = min(max(900, math.ceil((lines + 1) / 100) * 100), 999)  # hard ceiling (1000) 未満 (Check 443・#7894 の予行で 1000 を書いて止めた)
    row_tbl = (f"| `{f}` | {lines} | {cap} | `advisory` | ACD-{v} の確定時点の草案ヘッダ（英語の変更の一覧）の逐語の付録（議題 91）。"
               "FREEZE-DATA が sha256 で固定するので伸びない —— Check 365 と 454 は pin で外れる（予算は登録の印として置く）。 |\n")
    tbl_anchor = f"| `LICENSES/ACD-{v}-CHANGELIST.md` |"
    i = budget.find(tbl_anchor)
    if i >= 0:
        j = budget.index("\n", i) + 1
        budget = budget[:j] + row_tbl + budget[j:]
    data_anchor = f"LICENSES/ACD-{v}-CHANGELIST.md | 900 | advisory\n"
    if data_anchor in budget:
        budget = budget.replace(data_anchor, data_anchor + f"{f} | {cap} | advisory\n", 1)
    return budget


def selftest_errors() -> list[str]:
    import tempfile
    errors = []
    with tempfile.TemporaryDirectory(prefix="acd-extra-lists-") as td:
        lic = Path(td)
        (lic / "CHANGES-ACD-9.6.txt").write_text("main list\n", encoding="utf-8")
        (lic / "CHANGES-ACD-9.6-FROM-9.0.txt").write_text("ACD-9.6 -- DIFFERENCES FROM ACD-9.0 (DRAFT).\n\n   1. Old.\n", encoding="utf-8")
        (lic / "CHANGES-ACD-9.6-FROM-notes.txt").write_text("not a list\n", encoding="utf-8")
        found = [p.name for p in extra_lists(lic, "9.6")]
        if found != ["CHANGES-ACD-9.6-FROM-9.0.txt"]:
            errors.append(f"拾う file: {found}")
        new = appendix_file_text("9.6", "CHANGES-ACD-9.6-FROM-9.0.txt", (lic / "CHANGES-ACD-9.6-FROM-9.0.txt").read_text(encoding="utf-8"), "2026-12-31")
        if (appendix_file("9.6", "CHANGES-ACD-9.6-FROM-9.0.txt") != "ACD-9.6-CHANGELIST-FROM-9.0.md"
                or "## 付録: 確定時点の CHANGES-ACD-9.6-FROM-9.0.txt（逐語）" not in new or "   1. Old." not in new):
            errors.append("付録に逐語で写さない")
        ptr = pointer_text("CHANGES-ACD-9.6-FROM-9.0.txt", "9.6", "2026-12-31")
        if not ptr.startswith("ACD-9.6 -- DIFFERENCES FROM ACD-9.0. THIS LIST HAS BEEN FROZEN WITH ACD-9.6.") or "ACD-9.6-CHANGELIST-FROM-9.0.md" not in " ".join(ptr.split()):
            errors.append(f"pointer の形: {ptr[:80]}")
        mir = pointer_mirror("CHANGES-ACD-9.6-FROM-9.0.txt", "9.6", "2026-12-31")
        if "canonical-ref: LICENSES/ACD-9.6-CHANGELIST-FROM-9.0.md" not in mir or "## Audience-specific notes" not in mir:
            errors.append("mirror の形")
        # 議題 107 (2026-12-09): 案内の行の 2 つの形 (ITEMS-<x> と FROM-<x>) が両方とも元の位置へ戻り、移す前の一覧と byte で同じになる
        import sys
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from _lib_draft_counts import merge_from_lists, merged_from_names
        items = "   9.5-1. First restated item,\n       wrapped.\n\n   9.5-2. Second restated item.\n"
        part1 = "   Changes in this draft, relative to ACD-9.5:\n\n    * Section 1.1: a change.\n"
        whole = "ACD-9.6 -- CHANGES.\n\n  Intro.\n\n" + part1 + "\n  What differs from ACD-9.4:\n\n" + items + "\n   9.6-1. New item.\n"
        split = whole.replace(part1, "  (The changes from ACD-9.5 are in LICENSES/CHANGES-ACD-9.6-FROM-9.5.txt.)\n").replace(
            items, "  (Items 9.5-1 to 9.5-2 are in LICENSES/CHANGES-ACD-9.6-ITEMS-9.5.txt.)\n")
        (lic / "CHANGES-ACD-9.6.txt").write_text(split, encoding="utf-8")
        (lic / "CHANGES-ACD-9.6-FROM-9.5.txt").write_text("ACD-9.6 -- CHANGES FROM ACD-9.5.\n\n  About this list.\n\n" + part1.replace("   Changes", "  Changes"), encoding="utf-8")
        (lic / "CHANGES-ACD-9.6-ITEMS-9.5.txt").write_text("ACD-9.6 -- ITEMS 9.5-N.\n\n  About these items.\n\n" + items, encoding="utf-8")
        merged = merge_from_lists(lic / "CHANGES-ACD-9.6.txt")
        if merged != whole.replace("   Changes in this draft", "  Changes in this draft"):
            errors.append("案内の行の 2 つの形を元の位置へ byte で戻さない")
        if merged_from_names(split) != ["CHANGES-ACD-9.6-FROM-9.5.txt", "CHANGES-ACD-9.6-ITEMS-9.5.txt"]:
            errors.append(f"案内の行が名指す冊の順: {merged_from_names(split)}")
        if merged_from_names("  (Items 9.5-1 to 9.5-2 are in LICENSES/CHANGES-ACD-9.6-ITEMS-9.4.txt.)\n"):
            errors.append("項の版と冊の名の版が違う案内の行を拾う")
        if [q.name for q in merged_lists(lic, "9.6")] != ["CHANGES-ACD-9.6-FROM-9.5.txt", "CHANGES-ACD-9.6-ITEMS-9.5.txt"] \
                or [q.name for q in extra_lists(lic, "9.6")] != ["CHANGES-ACD-9.6-FROM-9.0.txt"]:
            errors.append("ITEMS の冊を差し戻す冊に数えない (または 2 つ目の一覧の付録に数える)")
        if not merged_pointer_text("CHANGES-ACD-9.6-ITEMS-9.5.txt", "9.6", "2026-12-31").startswith(
                "ACD-9.6 -- ITEMS 9.5-N. THIS LIST HAS BEEN FROZEN WITH ACD-9.6."):
            errors.append("ITEMS の冊の pointer の形")
    return errors


def run_selftest() -> int:
    import sys
    errs = selftest_errors()
    for e in errs:
        print(e, file=sys.stderr)
    print(f"extra-lists self-test: {9 - len(errs)} passed / 9")
    return 1 if errs else 0
