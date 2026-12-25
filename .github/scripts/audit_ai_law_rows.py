#!/usr/bin/env python3
"""audit_ai_law_rows.py — 外の AI (Gemini ほか) が台帳と法域の冊に足す「法令の行」の PR を、束ねる前に機械で照らす (議題 138 (a2)・2026-12-21・機械層 b4c023)。

なぜ在るか: Gemini が `ACD-1.6-UNIQUE-READING.md` と `ACD-1.0.jurisdictions*.md` へ、法令の条を ACD の条に紐付ける行を 1 本 1 行の PR で
送り続ける (12-21 に 48 本)。束は外の AI の文を数十まとめて入れるので、照らしが甘いと誤りもまとめて入る。採掘の条件の 4 点と重複を、
PR ごとに道具で当てる。採掘は #9666 を手で当てて 4 点とも合った —— その手順を道具にした。

当てるもの (PR の差で足された行ごと):
  (i)   名指した `rounds/…` の写しが main に在る。
  (ii)  根拠の段 (「根拠:」から「有利な側」/「逆側」の前まで) で「」に入れた語が、名指した写しのどれかに在る (空白を均して)。
  (iii) 「参照」と書いた条 (「63 条の 2 参照」ほか) が写しに在る (日本の条は漢数字の「第六十三条の二」で当てる)。無ければ、同じ行に
        「写しの外」と印があるか。
  (iv)  行が名指す ACD の § (§7.2(b) は 7.2) が在る —— UNIQUE-READING (1.6) の行は 1.6 草案に、法域の冊 (1.0 の名で 1.0 / 1.4 の番号も
        使う) の段は 1.0・1.4・1.5・1.6 のどれかに。行の *斜体の英語* が、名指した § の本文・名指した写し・1.4 以降の本文のどれかに在る
        (判例名や法の語の斜体は写しに在る —— 12-21 のドシエの照らし。初版の道具は § の本文だけを見て 31 本中 25 本を誤って NG にした)。
  当てる行: 足した行のうち、見出し (#) でなく「根拠」か § を持つもの。
  重複: 根拠の法令の名と最初の条が、main の UNIQUE-READING (1.6) と LEGAL-HOLES の全冊 (本冊と続きの冊・glob で探す)の、別の行に既に在る (候補として名指す —— 外すかは人)。
  消す行: PR が消す行ごとに、その文を最初に入れた commit (`git log -S` の最古) を出す (ドシエの条件: 由来を先に見る)。

    python3 .github/scripts/audit_ai_law_rows.py 9666 9554 …        # PR を名指す (作業ツリーは origin/main を含むこと)
    python3 .github/scripts/audit_ai_law_rows.py --ledger 9742 9744 …  # 台帳 LEGAL-HOLES の行の書き換え (議題 139 (A))
    python3 .github/scripts/audit_ai_law_rows.py --self-test

--ledger (議題 139 (A)・2026-12-21): 台帳の表の行 (| LH | 型 | 条 | 隙 | 発見元 | 法域 | 一次の法源 | 案 | 状態 |) を書き換える PR を、
LH の番号で旧と新の行に組み、欄ごとに「足した / 消した」を出す。一次の法源の欄への追記だけの行は「追記」、ほかの欄 (条・隙・案・状態) を
変える行・冊の間を移る行・新しい行・消える行は「要読み」(ドシエの読みで通すと書かれるまで束に入れない・統合への条件)。状態の欄を変える行は
「型 B」(不利な事実の状態を変える —— 1 本ずつ合議)。足した文には (i) 写しが在る (ii)「」の逐語と、link の #L の範囲があればその範囲に在る
(iv) 斜体が名指した § の本文・写し・1.4〜1.6 に在る、を当て、条の欄の条は 1.6 草案に在るかを見る。

出力: PR ごとの 1 行の表 (OK / NG / 読めない) と、NG の理由。終了コードは 1 本でも NG があれば 1。

限り (逆側): 語の照合は字面の一致で、写しの語を言い換えた正しい引用は NG に、写しにたまたま在る語を誤って使った行は OK に出る。
(iii) は「参照」の直前の条番号だけを見る。(iv) は斜体の英語の語だけを見て、効果の読みが正しいかは見ない —— 中身は冊の持ち主
(UNIQUE-READING は本文、jurisdictions はドシエ) が当てる (議題 138 (a3))。
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
L = ROOT / "LICENSES"
def books_on_main(names: list[str], first_lines: dict[str, str]) -> tuple[str, list[str], list[str]]:
    r"""(作業場の草案の名, 作業場の番号で書く冊 —— UNIQUE-READING と台帳, 凍結した版の本文 1.4 以降)。names は main の LICENSES/ の file 名、
    first_lines は草案の名 → 1 行目。版の名を直書きしない (2026-12-22・1.7 の台帳の形 (e)・採掘: 1.7 を開いた後も 1.6 の本文に当て続け、
    変わった語を「合う」と返す形だった)。作業場の版が自分の台帳か UNIQUE-READING を持たなければ、凍結した直前の版のものを使う (台帳の形 (i))。

    >>> n = ["ACD-1.4.txt", "ACD-1.5.txt", "ACD-1.6.txt", "ACD-1.6-DRAFT.txt", "ACD-1.7-DRAFT.txt", "ACD-1.6-UNIQUE-READING.md",
    ...      "ACD-1.6-LEGAL-HOLES.md", "ACD-1.6-LEGAL-HOLES-CLOSED.md", "ACD-1.0.txt"]
    >>> books_on_main(n, {"ACD-1.6-DRAFT.txt": "THIS DRAFT HAS BEEN FROZEN", "ACD-1.7-DRAFT.txt": "ACD-1.7 draft"})
    ('ACD-1.7-DRAFT.txt', ['ACD-1.6-UNIQUE-READING.md', 'ACD-1.6-LEGAL-HOLES.md', 'ACD-1.6-LEGAL-HOLES-CLOSED.md'], ['ACD-1.4.txt', 'ACD-1.5.txt', 'ACD-1.6.txt'])
    """
    drafts = [x for x in names if re.fullmatch(r"ACD-\d+\.\d+-DRAFT\.txt", x) and "HAS BEEN FROZEN" not in first_lines.get(x, "")]
    if len(drafts) != 1:
        raise SystemExit(f"作業場の草案が 1 つに定まらない: {drafts}")
    ver = lambda x: tuple(int(v) for v in re.match(r"ACD-(\d+)\.(\d+)", x).groups())
    wv = ver(drafts[0])
    books = []
    for pat in (r"ACD-{}-UNIQUE-READING\.md", r"ACD-{}-LEGAL-HOLES(?:-[\w-]+)?\.md"):
        for v in sorted({ver(x) for x in names if re.fullmatch(pat.format(r"\d+\.\d+"), x) and ver(x) <= wv}, reverse=True)[:1]:
            books += sorted((x for x in names if re.fullmatch(pat.format(re.escape(f"{v[0]}.{v[1]}")), x)),
                            key=lambda x: (not x.endswith("-HOLES.md"), x))
    texts = sorted((x for x in names if re.fullmatch(r"ACD-\d+\.\d+\.txt", x) and (1, 4) <= ver(x) < wv), key=ver)
    return drafts[0], books, texts


def main_books() -> tuple[str, list[str], list[str]]:
    names = [x.removeprefix("LICENSES/") for x in git("ls-tree", "-z", "--name-only", "origin/main", "LICENSES/").split("\0") if x]
    firsts = {x: git("show", f"origin/main:LICENSES/{x}").split("\n", 1)[0] for x in names if x.endswith("-DRAFT.txt")}
    return books_on_main(names, firsts)
KANJI = "〇一二三四五六七八九"


def kanji_number(n: int) -> str:
    """1〜9999 の算用数字を、法令の条番号の漢数字に。

    >>> [kanji_number(n) for n in (2, 10, 13, 63, 80, 100, 115, 1000)]
    ['二', '十', '十三', '六十三', '八十', '百', '百十五', '千']
    """
    out = ""
    for value, unit in ((1000, "千"), (100, "百"), (10, "十")):
        d, n = divmod(n, value)
        if d:
            out += ("" if d == 1 else KANJI[d]) + unit
    return out + (KANJI[n] if n else "")


def article_found(ref: str, snapshot: str) -> bool:
    """「63 条の 2」「Art. 13」「Section 39」の形の条が写しに在るか。日本の形は漢数字の「第六十三条の二」でも当てる。

    >>> s = "第六十三条の二 …\\nArticle 13. The author …\\n§ 39 Waiver"
    >>> [article_found(r, s) for r in ("63 条の 2", "63 条", "64 条", "Art. 13", "Section 39", "Art. 40")]
    [True, True, False, True, True, False]
    """
    m = re.fullmatch(r"(\d+)\s*条(?:\s*の\s*(\d+))?", ref.strip())
    if m:
        kan = "第" + kanji_number(int(m.group(1))) + "条" + ("の" + kanji_number(int(m.group(2))) if m.group(2) else "")
        arab = m.group(1) + r"\s*条" + (r"\s*の\s*" + m.group(2) if m.group(2) else "")
        return kan in snapshot or bool(re.search(r"(?<!\d)" + arab, snapshot))
    m = re.search(r"(\d+)", ref)
    return bool(m) and bool(re.search(r"(?:Art(?:icle|ículo|\.)?|§|Sec(?:tion|\.)?)\s*" + m.group(1) + r"(?!\d)", snapshot, re.I))


QUOTES = str.maketrans("", "", '"“”„‚‘’\'«»')


def squash(text: str) -> str:
    return " ".join(text.split())


def bare(text: str) -> str:
    """照合用: 空白を均し、引用符を全部落とし、小文字に („Der … が “Der … と同じに当たる)。

    >>> bare('„Der  Urheber“ darf') == bare('"der urheber" darf')
    True

    写しの側の編集の角括弧も均す (2026-12-21・採掘の実例: Nguyen の写しは "[m]utual manifestation of assent" と書き、行の
    *mutual manifestation of assent* が外れと出た)。

    >>> bare('"[m]utual manifestation of assent"') == bare('mutual manifestation of assent')
    True
    """
    return squash(re.sub(r"\[(\w)\]", r"\1", text).translate(QUOTES)).lower()


def audit_line(line: str, snapshots: dict[str, str | None], clauses: dict[str, str],
               other: dict[str, str] | None = None, corpus: str = "") -> list[str]:
    """1 行の (i)〜(iv) の NG の理由 (空なら OK)。snapshots は名指しうる写しの名 → 本文 (main に無ければ None)。

    >>> snaps = {"rounds/a.txt": "第七十九条 「出版権を設定」できる。第六十三条の二"}
    >>> cl = {"7.5": "You must not exclusively license the material.", "7.2": "x"}
    >>> ok = "- §7.5 | 根拠: 日本著作権法 79 条（写し `rounds/a.txt`）は「出版権を設定」でき | 逆側: *exclusively license* と違う（63 条の 2 参照）"
    >>> audit_line(ok, snaps, cl)
    []
    >>> audit_line(ok.replace("rounds/a.txt", "rounds/b.txt"), {**snaps, "rounds/b.txt": None}, cl)[0]
    '(i) 写しが main に無い: rounds/b.txt'
    >>> audit_line(ok.replace("「出版権を設定」", "「出版権を譲渡」"), snaps, cl)
    ['(ii) 「出版権を譲渡」が写しに無い']
    >>> audit_line(ok.replace("63 条の 2 参照", "64 条参照"), snaps, cl)
    ['(iii) 64 条 (参照) が写しに無く「写しの外」の印も無い']
    >>> audit_line(ok.replace("64", "x").replace("63 条の 2 参照", "64 条参照・写しの外"), snaps, cl)
    []
    >>> audit_line(ok.replace("*exclusively license*", "*sublicense*"), snaps, cl)
    ['(iv) *sublicense* が §7.5 の本文にも写しにも 1.4 以降の本文にも無い']
    >>> audit_line(ok.replace("§7.5", "§7.9"), snaps, cl)[0]
    '(iv) §7.9 が 作業場の草案に無い'
    >>> audit_line(ok.replace("§7.5", "§14.1"), snaps, cl, other={"14.1": "old"})[0]
    '(iv) §14.1 が 作業場の草案に無い (1.0〜1.5 の番号に在る)'
    >>> audit_line(ok.replace("*exclusively license*", "*Newzbin*"), {"rounds/a.txt": snaps["rounds/a.txt"] + " Newzbin"}, cl)
    []
    """
    bad = []
    named = sorted(set(re.findall(r"rounds/[\w.\-]+\.txt", line)))
    texts = []
    for name in named:
        if snapshots.get(name) is None:
            bad.append(f"(i) 写しが main に無い: {name}")
        else:
            texts.append(squash(snapshots[name]))
    if not named:
        bad.append("(i) rounds/ の写しを名指していない")
    body = " ".join(texts)
    head = re.search(r"根拠:(.*?)(?:有利な側|逆側|$)", line)
    for term in re.findall(r"「([^「」]{2,80})」", head.group(1) if head else ""):
        if texts and squash(term) not in body:
            bad.append(f"(ii) 「{term}」が写しに無い")
    for ref in re.findall(r"((?:\d+\s*条(?:\s*の\s*\d+)?)|(?:Art(?:icle|\.)?\s*\d+)|(?:Section\s*\d+))[^。（）]{0,4}参照", line):
        if texts and not article_found(ref, body) and "写しの外" not in line:
            bad.append(f"(iii) {ref} (参照) が写しに無く「写しの外」の印も無い")
    secs = sorted(set(re.findall(r"§(\d+\.\d+)", line)), key=lambda s: [int(x) for x in s.split(".")])
    for s in secs:
        if s not in clauses:
            bad.append(f"(iv) §{s} が 作業場の草案に無い" + (" (1.0〜1.5 の番号に在る)" if other and s in other else ""))
    named_text = bare(" ".join(clauses.get(s, "") for s in secs) + " " + body + " " + corpus)
    for word in italics(line):
        if secs and named_text.strip() and not italic_found(word, named_text):
            bad.append(f"(iv) *{word}* が §{'・§'.join(secs)} の本文にも写しにも 1.4 以降の本文にも無い")
    return bad


_FIRM_WORDS = {"inc", "ltd", "corp", "llc", "plc", "the", "and", "ors", "gmbh"}


def italic_found(word: str, hay: str) -> bool:
    """斜体の片が hay (bare 済み) に在るか。「X v. Y」の判例名は引用でなく名なので、当事者の名の最初の語 (3 字以上) が
    在るかだけを見る (2026-12-21・採掘: 写しは "Twentieth Century Fox Film Corp & Ors v Newzbin Ltd" のように名を略さず書き、
    行の *Twentieth Century Fox v. Newzbin* が逐語の照合で外れと出た)。

    当事者の名のどれか 1 語が在ればよい (2026-12-21・採掘の実例: *CCNV v. Reid* の写しは略さない名で書き CCNV を持たず、Reid だけが在る)。
    Inc・Ltd などの社名の語は数えず、語の境で当てる ("inc" が "including" に当たらない)。

    >>> hay = bare("Twentieth Century Fox Film Corp v Newzbin Ltd [2010] EWHC 608")
    >>> italic_found("Twentieth Century Fox v. Newzbin", hay), italic_found("Universal v. Sony", hay)
    (True, False)
    >>> italic_found("CCNV v. Reid", bare("Community for Creative Non-Violence v. Reid, 490 U.S. 730")), italic_found("Acme Inc. v. Foo Ltd.", bare("including"))
    (True, False)
    >>> italic_found("exclusively license", bare("may not exclusively license")), italic_found("sublicense", hay)
    (True, False)
    """
    parts = re.split(r"\s+v\.?\s+", word)
    if len(parts) == 2:
        names = [w for p in parts for w in re.findall(r"[A-Za-zÀ-ÿ][\w'’\-]{2,}", p) if w.lower() not in _FIRM_WORDS]
        return any(re.search(rf"(?<!\w){re.escape(bare(w))}(?!\w)", hay) for w in names)
    return bare(word) in hay


def italics(line: str) -> list[str]:
    """行の斜体 (*…*) のうち欧文の字を持つもの。太字 (**…**) は除き、引用符と「…」の省略で片に割る。非 ASCII (ü・é ほか) も拾う
    (2026-12-21・統合: 初めの照らしは ASCII だけを抜き、#9679 の *angemessene Vergütung* が素通りした)。

    >>> italics('**§5.1**: *exclusively license* と *angemessene Vergütung*、*"a b" … "c d"*、*著作者*')
    ['exclusively license', 'angemessene Vergütung', 'a b', 'c d']

    写しの編集の角括弧 (2026-12-21・採掘の照らしの誤検出): 1 字の [m] は括弧だけを外し ("[m]utual" → "mutual")、2 字以上の
    [the Licensor] と [...] は書き手が足した語なので、そこで片を割る。

    >>> italics('*"[m]utual consent"* と *"the [Licensor] shall not"* と *"a b [...] c d"*')
    ['mutual consent', 'the', 'shall not', 'a b', 'c d']
    """
    out = []
    for body in re.findall(r"(?<!\*)\*(?!\*)([^*\n]+?)(?<!\*)\*(?!\*)", line):
        body = re.sub(r"\[(\w)\]", r"\1", body)
        for frag in re.split(r"…|\.\.\.|\[[^\]]{2,}\]|\[…\]", body):
            frag = frag.strip().strip('"“”„‚\'‘’«»').strip()
            if re.search(r"[A-Za-zÀ-ÿ]", frag) and len(frag) >= 2:
                out.append(frag)
    return out


def law_key(line: str) -> tuple[str, str] | None:
    """根拠の法令の名と最初の条番号 (重複の照らしの鍵)。

    >>> law_key("- §7.5 | x | 根拠: 日本著作権法 79 条 1・2 項および 80 条（写し …")
    ('日本著作権法', '79')
    >>> law_key("- §2.6 | 根拠: Ley 312 de 2020 Art. 19 （写し") is None
    False
    >>> law_key("- §2.6 | 根拠なし") is None
    True
    """
    m = re.search(r"根拠:\s*([^\d（(|]{2,60}?)\s*(?:Art(?:icle|ículo|\.)?\s*|第|§\s*)?(\d+)", line)
    return (m.group(1).strip(), m.group(2)) if m else None


def cells(row: str) -> list[str]:
    r"""表の行を欄に割る (頭と末の | を外す)。欄の中の `\|` は割らない。

    >>> cells("| LH-1 | L4 | 1.3 | a \\| b | x |")
    ['LH-1', 'L4', '1.3', 'a \\| b', 'x']
    """
    return [c.strip() for c in re.split(r"(?<!\\)\|", row.strip().strip("|"))]


def cell_changes(old: str, new: str) -> tuple[str, str]:
    r"""1 つの欄の旧と新から (足した文, 消した文)。順を入れ替えただけの片は、消した側と足した側の両方に出る。

    >>> cell_changes("a b", "a b c")
    ('c', '')
    >>> cell_changes("7.2(b)・7.5・1.7 ↔ 2.5(b)", "1.7・2.3・2.5(b) ↔ 7.2(b)・7.5")[1] != ""
    True
    """
    import difflib
    sm = difflib.SequenceMatcher(None, old, new, autojunk=False)
    add = " ".join(new[b1:b2].strip() for op, a1, a2, b1, b2 in sm.get_opcodes() if op in ("insert", "replace") and new[b1:b2].strip())
    rem = " ".join(old[a1:a2].strip() for op, a1, a2, b1, b2 in sm.get_opcodes() if op in ("delete", "replace") and old[a1:a2].strip())
    return add, rem


LEDGER_COLS = ("LH", "型", "条", "隙", "発見元", "法域", "一次の法源", "案", "状態")


def ledger_pairs(diff: str) -> dict[str, dict[str, str]]:
    r"""PR の差から LH の番号ごとに {old, old_book, new, new_book} を組む (同じ番号の行を消して足すと書き換え)。

    >>> d = "+++ b/LICENSES/A.md\n-| LH-1 | L4 | 1.3 | x |\n+| LH-1 | L4 | 1.3 | x y |\n+++ b/LICENSES/B.md\n+| LH-2 | L1 | 2.3 | z |\n"
    >>> sorted((k, v.get("old_book"), v.get("new_book")) for k, v in ledger_pairs(d).items())
    [('LH-1', 'A.md', 'A.md'), ('LH-2', None, 'B.md')]
    """
    out: dict[str, dict[str, str]] = {}
    book = "?"
    for d in diff.splitlines():
        if d.startswith("+++ b/"):
            book = d[6:].removeprefix("LICENSES/")
        elif d[:1] in "+-" and d[1:3] == "| " and re.match(r"\| (LH-\d+) \|", d[1:]):
            lh = re.match(r"\| (LH-\d+) \|", d[1:]).group(1)
            side = "old" if d[0] == "-" else "new"
            out.setdefault(lh, {})[side] = d[1:]
            out[lh][side + "_book"] = book
    return out


def audit_ledger_row(pair: dict[str, str], snapshots: dict[str, str | None], clause: dict[str, str], corpus: str = "") -> tuple[str, list[str], list[str]]:
    r"""台帳の 1 行の書き換えの (種類, 欄ごとの変化, NG の理由)。種類は 追記 / 要読み / 型 B。

    >>> snaps = {"rounds/a.txt": "1\n第七十七条 専用実施権者は専有する。\n3\n"}
    >>> old = "| LH-9 | L1 | 1.7 | gap | x | JP | 特許法 | 案 | 開いている |"
    >>> new = old.replace("特許法", "特許法。[「専用実施権者は専有する。」](rounds/a.txt#L2-L2)")
    >>> audit_ledger_row({"old": old, "new": new, "old_book": "R.md", "new_book": "R.md"}, snaps, {"1.7": "x"})[::2]
    ('追記', [])
    >>> audit_ledger_row({"old": old, "new": new.replace("専有する。」", "持つ。」"), "old_book": "R.md", "new_book": "R.md"}, snaps, {"1.7": "x"})[2]
    ['(ii) 「専用実施権者は持つ。」が rounds/a.txt#L2-L2 の範囲に無い']
    >>> de = old.replace("特許法", 'UrhG ["Der Urheber kann aber … verzichten"](rounds/a.txt#L2-L3)')
    >>> audit_ledger_row({"old": old, "new": de, "old_book": "R.md", "new_book": "R.md"}, {"rounds/a.txt": "x\nDer Urheber kann aber\nunentgeltlich verzichten.\n"}, {"1.7": "x"})[2]
    []
    >>> audit_ledger_row({"old": old, "new": de.replace("aber", "nicht"), "old_book": "R.md", "new_book": "R.md"}, {"rounds/a.txt": "x\nDer Urheber kann aber\nunentgeltlich verzichten.\n"}, {"1.7": "x"})[2]
    ['(ii) 「Der Urheber kann nicht」が rounds/a.txt#L2-L3 の範囲に無い']
    >>> audit_ledger_row({"old": old, "new": de.replace("#L2-L3", "#L3-L4"), "old_book": "R.md", "new_book": "R.md"}, {"rounds/a.txt": "x\nDer Urheber kann aber\nunentgeltlich verzichten.\nz\n"}, {"1.7": "x"})[2]
    ['(ii) 「Der Urheber kann aber」は rounds/a.txt#L3-L4 の 1 行前か後にある (link の行がずれている)']
    >>> audit_ledger_row({"old": old, "new": new.replace("| 1.7 |", "| 1.3・1.7 |"), "old_book": "R.md", "new_book": "R.md"}, snaps, {"1.7": "x"})
    ('要読み', ['条 + (1.3・)', '一次の法源 +'], ['(iv) 条の欄の 1.3 が 作業場の草案に無い'])
    >>> audit_ledger_row({"old": old, "new": new.replace("開いている", "閉じた"), "old_book": "R.md", "new_book": "C.md"}, snaps, {"1.7": "x"})[:2]
    ('型 B', ['一次の法源 +', '状態 + (閉じた) − (開いている)', '冊の移動 R.md → C.md'])
    """
    old, new = pair.get("old"), pair.get("new")
    if old is None or new is None:
        return "要読み", ["新しい行" if old is None else "消える行"], []
    co, cn = cells(old), cells(new)
    changes, bad, kind = [], [], "追記"
    if len(co) != len(cn):
        return "要読み", [f"欄の数 {len(co)} → {len(cn)}"], []
    for i, (a, b) in enumerate(zip(co, cn)):
        if a == b:
            continue
        name = LEDGER_COLS[i] if i < len(LEDGER_COLS) else f"欄 {i + 1}"
        add, rem = cell_changes(a, b)
        short = (f" ({add[:40]})" if add and name != "一次の法源" else "") + (f" − ({rem[:40]})" if rem else "")
        changes.append(f"{name} " + ("+" if add else "") + short)
        if name == "状態":
            kind = "型 B"
        elif (name != "一次の法源" or rem) and kind != "型 B":
            kind = "要読み"
        if name == "条":
            for sec in re.findall(r"(?<![\d.])(\d+\.\d+)", add):
                if sec not in clause:
                    bad.append(f"(iv) 条の欄の {sec} が 作業場の草案に無い")
        if name == "一次の法源" or name == "隙" or name == "案":
            for name_ in sorted(set(re.findall(r"rounds/[\w.\-]+\.txt", add))):
                if snapshots.get(name_) is None:
                    bad.append(f"(i) 写しが main に無い: {name_}")
            # 行への link の文 ([「…」](rounds/x.txt#L3-L4)・["…"](…)): 引用符と「」を外し、範囲 (±1 行) の中に在るか
            for m in re.finditer(r"\[([^\]]{4,600})\]\(((rounds/[\w.\-]+\.txt)#L(\d+)(?:-L(\d+))?)\)", add):
                term, link, snap = m.group(1), m.group(2), m.group(3)
                if snapshots.get(snap) is None:
                    continue
                lines = snapshots[snap].split("\n")
                a1, a2 = int(m.group(4)), int(m.group(5) or m.group(4))
                for frag in re.split(r"…|\.\.\.", term.strip("「」")):
                    frag = frag.strip().strip('"“”„‚\'‘’«»').strip()
                    if len(frag) < 4:
                        continue
                    if bare(frag) not in bare(" ".join(lines[max(0, a1 - 2):a2 + 1])):
                        bad.append(f"(ii) 「{frag[:40]}」が {link} の範囲に無い")
                    elif bare(frag) not in bare(" ".join(lines[a1 - 1:a2])):  # ±1 行で当たる: link の行のずれ (12-21 の 9752 の型)
                        bad.append(f"(ii) 「{frag[:40]}」は {link} の 1 行前か後にある (link の行がずれている)")
            # link の無い「」: 名指した写しのどれかに在るか
            for term in re.findall(r"「([^「」]{2,200})」(?!\]\()", add):
                named = [snapshots[x] for x in re.findall(r"rounds/[\w.\-]+\.txt", add) if snapshots.get(x)]
                if named and squash(term) not in squash(" ".join(named)):
                    bad.append(f"(ii) 「{term[:40]}」が名指した写しに無い")
            texts = " ".join(snapshots[x] or "" for x in re.findall(r"rounds/[\w.\-]+\.txt", add) if x in snapshots)
            secs = sorted(set(re.findall(r"§(\d+\.\d+)", add)) | set(re.findall(r"(?<![\d.])(\d+\.\d+)", cn[2])))
            hay = bare(" ".join(clause.get(x, "") for x in secs) + " " + texts + " " + corpus)
            for word in italics(add):
                if not italic_found(word, hay):
                    bad.append(f"(iv) *{word[:40]}* が条の本文にも写しにも 1.4 以降の本文にも無い")
    if pair.get("old_book") != pair.get("new_book"):
        changes.append(f"冊の移動 {pair.get('old_book')} → {pair.get('new_book')}")
        kind = "型 B" if kind == "型 B" else "要読み"
    return kind, changes, bad


def ledger_main(prs: list[int]) -> int:
    sys.path.insert(0, str(Path(__file__).parent))
    from moved_clauses import clauses
    git("fetch", "-q", "origin", "main")
    dname, _, texts = main_books()
    draft = git("show", f"origin/main:LICENSES/{dname}")
    clause = clauses(draft)
    corpus = squash(" ".join(git("show", f"origin/main:LICENSES/{n}") for n in texts) + " " + draft)
    print("| PR | LH | 冊 | 種類 | 変えた欄 | 照らし |\n| :-- | :-- | :-- | :-- | :-- | :-- |")
    any_bad, reasons = False, []
    for n in prs:
        git("fetch", "-q", "origin", f"+refs/pull/{n}/head:refs/remotes/pr/{n}")
        diff = git("diff", f"origin/main...refs/remotes/pr/{n}", "--", "LICENSES/")
        pairs = ledger_pairs(diff)
        if not pairs:
            print(f"| {n} | - | - | 読めない | 台帳の行が無い | - |")
            any_bad = True
            continue
        for lh, pair in sorted(pairs.items()):
            names = set(re.findall(r"rounds/[\w.\-]+\.txt", pair.get("new", "")))
            snaps = {}
            for name in names:
                t = subprocess.run(["git", "show", f"origin/main:LICENSES/{name}"], capture_output=True, text=True, cwd=ROOT)
                if t.returncode:
                    t2 = subprocess.run(["git", "show", f"refs/remotes/pr/{n}:LICENSES/{name}"], capture_output=True, text=True, cwd=ROOT)
                    snaps[name] = t2.stdout if t2.returncode == 0 else None
                else:
                    snaps[name] = t.stdout
            kind, changes, bad = audit_ledger_row(pair, snaps, clause, corpus)
            any_bad |= bool(bad) or kind != "追記"
            book = pair.get("new_book") or pair.get("old_book")
            print(f"| {n} | {lh} | {book} | {kind} | {'; '.join(changes)} | {'OK' if not bad else 'NG ' + str(len(bad))} |")
            reasons += [f"{n} {lh}: {b}" for b in bad]
    if reasons:
        print("\n# NG の理由\n" + "\n".join(f"- {r}" for r in reasons))
    return 1 if any_bad else 0


def git(*a: str) -> str:
    return subprocess.run(["git", *a], capture_output=True, text=True, cwd=ROOT).stdout


def main(argv: list[str]) -> int:
    if argv[:1] in (["-h"], ["--help"]):
        print(__doc__)
        return 0
    if argv == ["--self-test"]:
        import doctest
        r = doctest.testmod()
        print(f"audit-ai-law-rows self-test: {r.attempted - r.failed} passed / {r.attempted}")
        return 1 if r.failed else 0
    if argv[:1] == ["--ledger"] and len(argv) > 1:
        return ledger_main([int(x) for x in argv[1:]])
    if not argv or argv[0].startswith("-"):
        print(__doc__)
        return 2
    sys.path.insert(0, str(Path(__file__).parent))
    from moved_clauses import clauses
    git("fetch", "-q", "origin", "main")
    dname, books, texts = main_books()
    clause = clauses(git("show", f"origin/main:LICENSES/{dname}"))
    olds = [git("show", f"origin/main:LICENSES/{n}") for n in ("ACD-1.0.txt", *texts)]
    other = {}
    for t in olds:
        other.update(clauses(t))
    corpus = squash(" ".join(olds[1:]) + " " + git("show", f"origin/main:LICENSES/{dname}"))
    ledgers = {n: git("show", f"origin/main:LICENSES/{n}") for n in books}
    print("| PR | 冊 | 足した行 | (i)〜(iv) | 重複の候補 | 消す行の由来 |\n| :-- | :-- | :-- | :-- | :-- | :-- |")
    any_bad, reasons = False, []
    for n in [int(x) for x in argv]:
        git("fetch", "-q", "origin", f"+refs/pull/{n}/head:refs/remotes/pr/{n}")
        diff = git("diff", f"origin/main...refs/remotes/pr/{n}", "--", "LICENSES/")
        added, removed, book = [], [], "?"
        for d in diff.splitlines():
            if d.startswith("+++ b/"):
                book = d[6:].removeprefix("LICENSES/")
            elif d.startswith("+") and not d.startswith("+++") and not d[1:].lstrip().startswith("#") and re.search(r"根拠|§\d", d):
                added.append((book, d[1:]))
            elif d.startswith("-") and not d.startswith("---") and d[1:].strip():
                removed.append((book, d[1:]))
        bad, dups, origins = [], [], []
        for bk, line in added:
            names = set(re.findall(r"rounds/[\w.\-]+\.txt", line))
            snaps = {}
            for name in names:
                t = subprocess.run(["git", "show", f"origin/main:LICENSES/{name}"], capture_output=True, text=True, cwd=ROOT)
                if t.returncode:  # 同じ PR が写しも足すなら、PR の head の写しを使う (main に無い写しは (i) で名指す)
                    t2 = subprocess.run(["git", "show", f"refs/remotes/pr/{n}:LICENSES/{name}"], capture_output=True, text=True, cwd=ROOT)
                    snaps[name] = t2.stdout if t2.returncode == 0 else None
                else:
                    snaps[name] = t.stdout
            if bk in books:  # 作業場の番号で書く冊 (UNIQUE-READING と台帳)
                bad += audit_line(line, snaps, clause, other, corpus)
            else:  # 法域の冊は 1.0 / 1.4 の番号でも書く: どの版の条でも在ればよい
                bad += [b for b in audit_line(line, snaps, {**other, **clause}, None, corpus)]
            key = law_key(line)
            if key:
                for ln, text in ledgers.items():
                    hits = [x for x in text.splitlines() if key[0] in x and re.search(rf"(?<!\d){key[1]}\s*条|Art(?:icle|\.)?\s*{key[1]}(?!\d)", x)
                            and squash(x) != squash(line)]
                    if hits:
                        dups.append(f"{ln} に {len(hits)} 行 ({key[0]} {key[1]})")
        for bk, line in removed:
            frag = squash(line)[:60]
            first = git("log", "--reverse", "--format=%h %as %s", "-S", line.strip()[:60], "--", f"LICENSES/{bk}").splitlines()
            origins.append(f"{frag[:30]}… ← {first[0][:60] if first else '由来不明'}")
        any_bad |= bool(bad)
        books = ", ".join(sorted({b for b, _ in added})) or "-"
        print(f"| {n} | {books} | {len(added)} | {'OK' if not bad else 'NG ' + str(len(bad))} | {'; '.join(dups) or '-'} | "
              f"{'; '.join(origins) or '-'} |")
        reasons += [f"{n}: {b}" for b in bad]
    if reasons:
        print("\n# NG の理由\n" + "\n".join(f"- {r}" for r in reasons))
    return 1 if any_bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
