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
        使う) の段は 1.0・1.4・1.5・1.6 のどれかに。行の *斜体の英語* が、名指した § の本文・名指した写し・1.4〜1.6 の本文のどれかに在る
        (判例名や法の語の斜体は写しに在る —— 12-21 のドシエの照らし。初版の道具は § の本文だけを見て 31 本中 25 本を誤って NG にした)。
  当てる行: 足した行のうち、見出し (#) でなく「根拠」か § を持つもの。
  重複: 根拠の法令の名と最初の条が、main の UNIQUE-READING (1.6) と LEGAL-HOLES の 4 冊の、別の行に既に在る (候補として名指す —— 外すかは人)。
  消す行: PR が消す行ごとに、その文を最初に入れた commit (`git log -S` の最古) を出す (ドシエの条件: 由来を先に見る)。

    python3 .github/scripts/audit_ai_law_rows.py 9666 9554 …        # PR を名指す (作業ツリーは origin/main を含むこと)
    python3 .github/scripts/audit_ai_law_rows.py --self-test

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
LEDGERS = ("ACD-1.6-UNIQUE-READING.md", "ACD-1.6-LEGAL-HOLES.md", "ACD-1.6-LEGAL-HOLES-REMAINING.md",
           "ACD-1.6-LEGAL-HOLES-CLOSED.md", "ACD-1.6-LEGAL-HOLES-CLOSED-2.md")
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
    """
    return squash(text.translate(QUOTES)).lower()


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
    ['(iv) *sublicense* が §7.5 の本文にも写しにも 1.4〜1.6 の本文にも無い']
    >>> audit_line(ok.replace("§7.5", "§7.9"), snaps, cl)[0]
    '(iv) §7.9 が 1.6 草案に無い'
    >>> audit_line(ok.replace("§7.5", "§14.1"), snaps, cl, other={"14.1": "old"})[0]
    '(iv) §14.1 が 1.6 草案に無い (1.0〜1.5 の番号に在る)'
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
            bad.append(f"(iv) §{s} が 1.6 草案に無い" + (" (1.0〜1.5 の番号に在る)" if other and s in other else ""))
    named_text = bare(" ".join(clauses.get(s, "") for s in secs) + " " + body + " " + corpus)
    for word in italics(line):
        if secs and named_text.strip() and bare(word) not in named_text:
            bad.append(f"(iv) *{word}* が §{'・§'.join(secs)} の本文にも写しにも 1.4〜1.6 の本文にも無い")
    return bad


def italics(line: str) -> list[str]:
    """行の斜体 (*…*) のうち欧文の字を持つもの。太字 (**…**) は除き、引用符と「…」の省略で片に割る。非 ASCII (ü・é ほか) も拾う
    (2026-12-21・統合: 初めの照らしは ASCII だけを抜き、#9679 の *angemessene Vergütung* が素通りした)。

    >>> italics('**§5.1**: *exclusively license* と *angemessene Vergütung*、*"a b" … "c d"*、*著作者*')
    ['exclusively license', 'angemessene Vergütung', 'a b', 'c d']
    """
    out = []
    for body in re.findall(r"(?<!\*)\*(?!\*)([^*\n]+?)(?<!\*)\*(?!\*)", line):
        for frag in re.split(r"…|\.\.\.", body):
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


def git(*a: str) -> str:
    return subprocess.run(["git", *a], capture_output=True, text=True, cwd=ROOT).stdout


def main(argv: list[str]) -> int:
    if argv == ["--self-test"]:
        import doctest
        r = doctest.testmod()
        print(f"audit-ai-law-rows self-test: {r.attempted - r.failed} passed / {r.attempted}")
        return 1 if r.failed else 0
    if not argv or argv[0].startswith("-"):
        print(__doc__)
        return 2
    sys.path.insert(0, str(Path(__file__).parent))
    from moved_clauses import clauses
    git("fetch", "-q", "origin", "main")
    clause = clauses(git("show", "origin/main:LICENSES/ACD-1.6-DRAFT.txt"))
    olds = [git("show", f"origin/main:LICENSES/{n}") for n in ("ACD-1.0.txt", "ACD-1.4.txt", "ACD-1.5.txt")]
    other = {}
    for t in olds:
        other.update(clauses(t))
    corpus = squash(" ".join(olds[1:]) + " " + git("show", "origin/main:LICENSES/ACD-1.6-DRAFT.txt"))
    ledgers = {n: git("show", f"origin/main:LICENSES/{n}") for n in LEDGERS}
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
            if bk.startswith("ACD-1.6-"):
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
