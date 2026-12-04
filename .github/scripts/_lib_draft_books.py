"""作業版の読みの冊 (UNIQUE-READING・CLAUSE-REFERENCE-DRAFT) が 0 冊のとき、黙らずに理由を言うか止まる (2026-12-04・本文の案・機械層)。

**なぜ在るか**: _lib_draft_counts.stale_draft_quotes は「.txt の無い版」の ACD-1.N-UNIQUE-READING.md と
ACD-1.N-CLAUSE-REFERENCE-DRAFT.md を作業版の冊として読む。1.5 の確定 (2026-12-04) で両方が凍結版の冊になり、作業版 (1.6) の冊は
0 冊 —— 草案の引用の照らしが空で通る (安全網の規律 (3)「無いと黙る gate は RED にする」・ドシエの指摘)。

**形** (本文の案): 草案の区切り線より下が、直前の凍結版 (確定の順で 1 つ前) と版の名を除いて同文のあいだは、冊を空で作らない
(写すと 2 冊が drift する・読みの行は凍結版の冊が持つ) —— 「0 冊、理由つき」で通す。同文でなくなった (試作を草案に入れた) のに
冊が無ければ止める。冊は最初の試作を入れる PR で作る。

**逆側**: 冊が在るかだけを見て、冊の行が草案の変わった条を全部覆うかは見ない。版の名の置換は ACD-N.M・Version N.M・
Dedication N.M の 3 つの形だけを揃えて比べる。
"""
from __future__ import annotations

import re
from pathlib import Path

RULE = "-" * 80
BOOKS = ("UNIQUE-READING.md", "CLAUSE-REFERENCE-DRAFT.md")


def _body(text: str, v: str) -> str:
    body = text.split("\n" + RULE + "\n", 1)[-1]
    return re.sub(rf"(?<=ACD-){re.escape(v)}\b|(?<=Version ){re.escape(v)}\b|(?<=Dedication ){re.escape(v)}\b", "N.M", body)


def draft_books_state(lic: Path) -> tuple[bool, str]:
    """(緑か, 文)。作業版の読みの冊が在るか、無いなら草案が直前の凍結版と同文か。"""
    drafts = [p for p in sorted(lic.glob("ACD-1.*-DRAFT.txt"))
              if re.fullmatch(r"ACD-1\.\d+-DRAFT\.txt", p.name) and "HAS BEEN FROZEN" not in p.read_text(encoding="utf-8").split("\n", 1)[0]]
    if len(drafts) != 1:
        return False, f"作業中の草案が 1 つに定まらない: {[p.name for p in drafts]}"
    v = re.fullmatch(r"ACD-(1\.\d+)-DRAFT\.txt", drafts[0].name).group(1)
    missing = [f"ACD-{v}-{b}" for b in BOOKS if not (lic / f"ACD-{v}-{b}").exists()]
    if not missing:
        return True, f"作業版 ACD-{v} の読みの冊 {len(BOOKS)} 冊が在る"
    minor = int(v.split(".")[1])
    frozen = sorted((int(m.group(1)), p) for p in lic.glob("ACD-1.*.txt")
                    if (m := re.fullmatch(r"ACD-1\.(\d+)\.txt", p.name)) and int(m.group(1)) < minor)
    if not frozen:
        return False, f"作業版 ACD-{v} の読みの冊 {missing} が無く、比べる直前の凍結版も無い"
    prev = f"1.{frozen[-1][0]}"
    same = _body(drafts[0].read_text(encoding="utf-8"), v) == _body(frozen[-1][1].read_text(encoding="utf-8"), prev)
    if same:
        return True, (f"作業版 ACD-{v} の読みの冊 {missing} は 0 冊 —— 草案の本文は ACD-{prev} と同文 (版の名を除く) で、"
                      f"読みの行は凍結版の冊 (ACD-{prev}-UNIQUE-READING.md・ACD-{prev}.clause-reference.md) が持つ")
    return False, (f"草案 ACD-{v} の本文が ACD-{prev} と違う (試作が入った) のに、作業版の読みの冊 {missing} が無い —— "
                   "草案の引用の照らし (470 の問いの引用の枝) が空で通る。冊を作り、変わった条の行を書く (他の条は凍結版の冊を指す)")


def uncovered_changed_clauses(lic: Path) -> tuple[list[str], list[str]]:
    """(草案が直前の凍結版から動かした条, そのうち作業版の UNIQUE-READING に「- §N」の行が無い条)。ADVISORY (議題 73 のドシエの条件)。

    冊が在るだけの BLOCKING は 11-19 の 468ac の型 (在るが中身が追いつかない) なので、動かした条ごとに読みの行が 1 つ以上在るかを
    数える。草案が凍結版と同文なら ([], [])、冊が無ければ (動かした条, []) —— 冊の無いことは draft_books_state (BLOCKING) が見る。
    草案から消えた条は数えない (読む文が無い)。"""
    from moved_clauses import clauses
    drafts = [p for p in sorted(lic.glob("ACD-1.*-DRAFT.txt"))
              if re.fullmatch(r"ACD-1\.\d+-DRAFT\.txt", p.name) and "HAS BEEN FROZEN" not in p.read_text(encoding="utf-8").split("\n", 1)[0]]
    if len(drafts) != 1:
        return [], []
    v = re.fullmatch(r"ACD-(1\.\d+)-DRAFT\.txt", drafts[0].name).group(1)
    minor = int(v.split(".")[1])
    frozen = sorted((int(m.group(1)), p) for p in lic.glob("ACD-1.*.txt")
                    if (m := re.fullmatch(r"ACD-1\.(\d+)\.txt", p.name)) and int(m.group(1)) < minor)
    if not frozen:
        return [], []
    prev = f"1.{frozen[-1][0]}"
    a = clauses(_body(drafts[0].read_text(encoding="utf-8"), v))
    b = clauses(_body(frozen[-1][1].read_text(encoding="utf-8"), prev))
    key = lambda c: tuple(int(x) for x in c.split("."))
    changed = sorted((c for c in a if a[c] != b.get(c)), key=key)
    book = lic / f"ACD-{v}-UNIQUE-READING.md"
    if not changed or not book.exists():
        return changed, []
    rows = set(re.findall(r"^- §(\d+\.\d+)", book.read_text(encoding="utf-8"), re.M))
    return changed, [c for c in changed if c not in rows]


def selftest_errors() -> list[str]:
    import tempfile
    errors = []
    with tempfile.TemporaryDirectory(prefix="acd-books-") as td:
        lic = Path(td)
        body = "\n" + RULE + "\n  Version {v}\n  Short identifier: ACD-{v}\n  1.6  Clause 1.6 stays.\n"
        (lic / "ACD-1.8.txt").write_text("frozen" + body.format(v="1.8"), encoding="utf-8")
        draft = lic / "ACD-1.9-DRAFT.txt"
        for name, text, books, want in (
                ("同文で冊なし", "draft" + body.format(v="1.9"), (), True),
                ("違うのに冊なし", "draft" + body.format(v="1.9").replace("stays", "changes"), (), False),
                ("違って冊あり", "draft" + body.format(v="1.9").replace("stays", "changes"), BOOKS, True),
                ("冊が 1 冊だけ", "draft" + body.format(v="1.9").replace("stays", "changes"), BOOKS[:1], False)):
            for b in BOOKS:
                (lic / f"ACD-1.9-{b}").unlink(missing_ok=True)
            for b in books:
                (lic / f"ACD-1.9-{b}").write_text("x", encoding="utf-8")
            draft.write_text(text, encoding="utf-8")
            got = draft_books_state(lic)[0]
            if got != want:
                errors.append(f"{name}: 期待 {want} / 実際 {got}")
        # 動かした条ごとの読みの行 (ADVISORY の本体・BLOCKING の自己検査で守る)
        draft.write_text("draft" + body.format(v="1.9").replace("stays", "changes"), encoding="utf-8")
        (lic / "ACD-1.9-UNIQUE-READING.md").write_text("- §1.1 | x |\n", encoding="utf-8")
        got_rows = uncovered_changed_clauses(lic)
        if got_rows != (["1.6"], ["1.6"]):
            errors.append(f"動かした条に行が無い: 期待 (['1.6'], ['1.6']) / 実際 {got_rows}")
        (lic / "ACD-1.9-UNIQUE-READING.md").write_text("- §1.6 | x |\n", encoding="utf-8")
        if uncovered_changed_clauses(lic) != (["1.6"], []):
            errors.append(f"動かした条に行が在る: 実際 {uncovered_changed_clauses(lic)}")
    return errors
