#!/usr/bin/env python3
"""add_law_snapshot.py — 法令の条を取得した結果を、LICENSES/rounds/ に写しとして置く一式 (2026-11-20・5 人の分担「関連法令の一次資料を読む」)。

**なぜ在るか**: 2026-11-16〜18 に 30・2f が法令の写しを手で 20 本ほど置いた。ヘッダの書き方 (Source / Retrieved / Form)・mirror doc・
rounds/README の在庫表の 1 行・runbook §9 の数を毎回手で揃えていて、取得の日時 (UTC) と取得した条の範囲と本文の sha256 は書いて
いなかった。「どの版の文を、いつ、どの条だけ取ったか」が後から確かめられないと、§18 の「法源を当てた」が測れない。

**取得はこの道具の外で行う**: このリポジトリの自走では curl などの直接取得が許されていないので、各自が WebFetch で 1 条ずつ取得し、
返った逐語の片を本文ファイルに書いてから、この道具で置く。だから写しは **バイト単位の写しではない** (道具がモデルを通して返す)。
ヘッダの Form にそう書き、本文の sha256 は「この写しの本文」の hash (原文の hash ではない) と明記する。
取得日時は --retrieved-at にタイムゾーンつきで渡す。保存した現在時刻を取得日時に読み替えない。
--url は空白・改行を含まない絶対 HTTP(S) URL に限り、複数の出所は --url を繰り返す。到達性や公式性は取得時に確かめる。
PDF から手元で取り出したときは --pdf-tool でその道具を名指し、Form をモデルを通さない取り出しとして書く。--clauses は既定で作業中の
草案の番号で、凍結した版の番号なら --clauses-of <版> (2026-11-30・7f)。--dry-run は書く前にヘッダを出す。

**本文ファイルの形**: 条ごとに `===== <法令の名> <条> (<見出し>) =====` の行で区切り、続く行に逐語の片を「」か "…" で置く。
道具は区切りの数を数え、`--articles` に挙げた条と区切りの見出しを照らす (挙げたのに無い条・無いのに在る条を出して止まる)。
注記の行 (道具が言い換えで返した部分を書き残す行など) は、行頭を `（注）` か `(Note)` で始める。逐語の片の数に入れず、ヘッダに
「逐語の片 N 行・注記 M 行」と分けて書く (2026-11-20・30: 特許法 94 条 1 項の後半の言い換えの注記が逐語と同じに数えられた)。

**書くもの**: `LICENSES/rounds/<YYYY-MM-DD>-<slug>-snapshot.txt` (既に在れば止まる)・mirror doc・rounds/ の在庫表 (分冊) の 1 行。
最後に写し・mirror・在庫表の分冊を git add して `sync_stated_counts.py --apply` を回し、未 stage のまま残った file を名指す。--dry-run は何も書かない。
書く前に (--dry-run でも)、この写しで古くなりうる「写しは無い」の句を `find_stale_absence.py` の読みで並べ、当たった鍵と写しの行を
添える (2026-12-19・機械層。古い句の少なくとも 16 行は、句が先に書かれ後で写しが置かれた型だった)。止めはしない —— 候補を開いて確かめ、
写しが句の言う物を逐語で持つなら、句の直後に〔日付 補い（役）: `rounds/<写しの名>` が持つ〕と書く。

使い方:
    python3 .github/scripts/add_law_snapshot.py --slug us-17-usc-203-1201 --law "17 U.S.C. (United States Code, Title 17)" \\
        --url "https://uscode.house.gov/view.xhtml?req=granuleid:USC-prelim-title17-section203" --url "https://uscode.house.gov/view.xhtml?req=granuleid:USC-prelim-title17-section1201" \\
        --articles "§203" "§1201" --by portfolio-9b --body /path/to/body.txt --retrieved-at 2026-11-20T09:30:00Z \\
        --why "§2.2・§4.1 の irrevocable と §5.2(a) の技術的手段が当たる米国の法源。" --clauses "2.2" "4.1" "5.2" \\
        --row "**観測（17 U.S.C. §203・§1201・WebFetch の逐語の片で、バイト単位の写しではない）**" --who "米国法典" [--dry-run]
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[2]
ROUNDS = ROOT / "LICENSES" / "rounds"
DIV = re.compile(r"^===== (.+?) =====$", re.M)
NOTE = re.compile(r"^\s*(?:（注）|\(Note\))")


def source_url(value: str) -> str:
    r"""Source の 1 行へ、そのまま保存できる絶対 HTTP(S) URL だけを受け取る。

    到達性や公式サイトかどうかは検査しない。取得はこの道具の外で行う。

    >>> source_url('https://uscode.house.gov/view.xhtml?req=section203#text')
    'https://uscode.house.gov/view.xhtml?req=section203#text'
    >>> source_url('HTTP://example.invalid/legal%20text')
    'HTTP://example.invalid/legal%20text'
    >>> invalid = ['', '  ', '\t', '\n', 'https://example.invalid/\nLaw: other',
    ...            'https://example.invalid/\rSource: other', 'https://example.invalid/a\tb',
    ...            'https://example.invalid/two words', ' https://example.invalid/a',
    ...            'https://example.invalid/a ', 'sources/law.html', '//example.invalid/law',
    ...            'file:///tmp/law.txt', 'https://', 'https:example.invalid/a',
    ...            'https://[::1/law', 'https://example.invalid:bad/law', 'https://example.invalid/\x7f']
    >>> rejected = 0
    >>> for value in invalid:
    ...     try:
    ...         _ = source_url(value)
    ...     except argparse.ArgumentTypeError:
    ...         rejected += 1
    >>> rejected == len(invalid)
    True
    """
    if not value or any(char.isspace() or ord(char) < 32 or ord(char) == 127 for char in value):
        raise argparse.ArgumentTypeError("取得元の URL は空欄にせず、空白・改行・制御文字を含めない")
    try:
        parts = urlsplit(value)
        if parts.scheme not in ("http", "https") or not parts.hostname:
            raise ValueError("absolute HTTP(S) source required")
        _ = parts.port  # 数でない port や壊れた IPv6 の authority も保存しない。
    except ValueError as exc:
        raise argparse.ArgumentTypeError("取得元にはホストを持つ絶対 HTTP(S) URL を指定する") from exc
    return value  # strip や URL の組み直しで取得元の綴りを変えない。


def norm(s: str) -> str:
    return re.sub(r"[\s§第条]", "", s).lower()


def article_in_heading(article: str, heading: str) -> bool:
    """条の表示を当て、法典の編番号や法律の制定年をその条と数えない。

    >>> article_in_heading("§17", "17 U.S.C. §203 (Termination)")
    False
    >>> article_in_heading("17", "17 U.S.C. §203 (Termination)")
    False
    >>> article_in_heading("§1988", "Copyright, Designs and Patents Act 1988 section 87")
    False
    >>> article_in_heading("第17条", "平成17年 法律第108号 第30条")
    False
    >>> article_in_heading("§203", "17 U.S.C. §203 (Termination)")
    True
    >>> article_in_heading("203", "17 U.S.C. §203 (Termination)")
    True
    >>> article_in_heading("第2条", "法律 第2条（定義）")
    True
    >>> article_in_heading("195AM", "Copyright Act 1968 section 195AM(2) (duration)")
    True
    >>> article_in_heading("§20", "17 U.S.C. §203 (Termination)")
    False
    >>> article_in_heading("第2条", "著作権法 第20条（同一性保持権）")
    False
    >>> article_in_heading("§305", "BGB §305c (Clauses)")
    False
    >>> article_in_heading("第2条", "法律 第2条の2（枝番号）")
    False
    >>> article_in_heading("section 195AM", "section 195AM(2) (duration)")
    True
    >>> article_in_heading("§20", "Regulation §20.3 (Requirements)")
    False
    >>> article_in_heading("§20", "Regulation §20-3 (Requirements)")
    False
    >>> article_in_heading("§20", "Regulation §20(1) (Requirements)")
    True
    >>> article_in_heading("§20", "Regulation §20. Requirements")
    True
    >>> article_in_heading("XII ZR 29/15", "BGH XII ZR 29/15 (Judgment)")
    True
    >>> article_in_heading("14 and 24", "Pfizer v Moderna paragraphs 10, 14 and 24")
    True
    >>> article_in_heading("", "Act section 20")
    False
    """
    identifier = norm(article)
    if not identifier:
        return False
    number_chars = "0-9a-z一二三四五六七八九十百千万億〇零"
    tail = r"(?![" + number_chars + r"]|\s*(?:の|[.\-])\s*[0-9一二三四五六七八九十])"
    spaced = lambda s: r"\s*".join(map(re.escape, s))
    jp = re.fullmatch(r"第\s*(.+?)\s*条(?:\s*の\s*(.+))?", article.strip())
    if jp:
        pattern = r"第\s*" + spaced(norm(jp.group(1))) + r"\s*条"
        if jp.group(2):
            pattern += r"\s*の\s*" + spaced(norm(jp.group(2)))
        else:
            pattern += r"(?!\s*の\s*[0-9一二三四五六七八九十])"
        return re.search(pattern + tail, heading.lower()) is not None
    # §付き、または裸の番号は条を示す接頭辞の直後で照合する。数字を全見出しから探すと Title 17 や Act 1988 に当たる。
    bare_number = re.fullmatch(r"\d[\da-z]*(?:[.\-]\d[\da-z]*)*(?:\([\da-z]+\))*", article.strip().lower())
    if article.lstrip().startswith("§") or bare_number:
        prefix = r"(?:§\s*|\b(?:sections?|articles?)\s+|\b(?:s|art)\.\s*)"
        pattern = prefix + spaced(identifier) + tail
        return re.search(pattern, heading.lower()) is not None
    # 法令名を含む条名、判決番号、paragraph 等の完全な指定は、従来どおり指定された語全体を当てる。
    haystack = re.sub(r"[§第条]", " ", heading).lower()
    pattern = r"(?<![" + number_chars + r"の.\-])" + spaced(identifier) + tail
    return re.search(pattern, haystack) is not None


def note_line_count(body: str) -> int:
    r"""最初の条見出しより前も含め、保存する本文全体の明示注記行を数える。

    >>> note_line_count('（注）判決全文ではなく要旨。\n===== Example =====\n"Quoted words."\n')
    1
    >>> note_line_count('(Note) Scope.\n（注）取得方法。\n===== Example =====\n"Quoted words."\n')
    2
    >>> note_line_count('===== Example =====\n"Quoted words."\n  (Note) Limit.\n')
    1
    >>> note_line_count('(Note) Before.\n===== First =====\n（注）内部。\n===== Second =====\n(Note) After.\n')
    3
    >>> note_line_count('===== Example =====\n"A quotation mentions (Note) in its sentence."\n')
    0
    """
    return sum(1 for line in body.split("\n") if NOTE.match(line))


def verbatim_line_count(part: str) -> int:
    r"""注記以外の、閉じた非空の引用が含む行数。引用符だけを逐語の片と数えない。

    >>> verbatim_line_count('"A complete quotation."')
    1
    >>> verbatim_line_count('""')
    0
    >>> verbatim_line_count('"')
    0
    >>> verbatim_line_count('「」')
    0
    >>> verbatim_line_count('“Quoted words.”')
    1
    >>> verbatim_line_count('「引用した言葉」')
    1
    >>> verbatim_line_count('"first line\nsecond line"')
    2
    >>> verbatim_line_count('(Note) "Explanation only."')
    0
    >>> verbatim_line_count('「  」')
    0
    >>> verbatim_line_count('"First."\n「Second.」')
    2
    """
    text = "\n".join("" if NOTE.match(line) else line for line in part.split("\n"))
    lines = set()
    for pattern in (r'"([^"]*)"', r"「([^」]*)」", r"“([^”]*)”"):
        for match in re.finditer(pattern, text):
            quote = match.group(1)
            if not any(char.isalnum() for char in quote):
                continue
            first = text.count("\n", 0, match.start(1))
            lines.update(first + i for i, line in enumerate(quote.split("\n")) if line.strip())
    return len(lines)


def snapshot_draft(licenses: Path) -> Path:
    """Applied to に名乗る草案を一意に定める。版の1桁目で候補を落とさない。

    >>> import tempfile
    >>> with tempfile.TemporaryDirectory() as directory:
    ...     root = Path(directory)
    ...     first = root / 'ACD-1.5-DRAFT.txt'
    ...     second = root / 'ACD-1.6-DRAFT.txt'
    ...     _ = first.write_text('Active draft')
    ...     print(snapshot_draft(root).name)
    ...     _ = second.write_text('Another active draft')
    ...     try:
    ...         snapshot_draft(root)
    ...     except ValueError:
    ...         print('ambiguous rejected')
    ...     _ = first.write_text('HAS BEEN FROZEN')
    ...     print(snapshot_draft(root).name)
    ...     _ = second.rename(root / 'ACD-2.0-DRAFT.txt')
    ...     print(snapshot_draft(root).name)
    ...     (root / 'ACD-2.0-DRAFT.txt').unlink()
    ...     try:
    ...         snapshot_draft(root)
    ...     except ValueError:
    ...         print('missing rejected')
    ACD-1.5-DRAFT.txt
    ambiguous rejected
    ACD-1.6-DRAFT.txt
    ACD-2.0-DRAFT.txt
    missing rejected
    """
    candidates = [path for path in sorted(licenses.glob("ACD-*-DRAFT.txt"))
                  if re.fullmatch(r"ACD-\d+\.\d+-DRAFT\.txt", path.name)
                  and "HAS BEEN FROZEN" not in path.read_text(encoding="utf-8").split("\n", 1)[0]]
    if len(candidates) != 1:
        raise ValueError(f"作業中の草案が1つに定まらない: {[path.name for path in candidates]}")
    return candidates[0]


def retrieval_time(value: str) -> datetime.datetime:
    """取得済み資料の日時を UTC にする。保存日時・ローカルの時差は推測しない。

    >>> retrieval_time('2026-11-20T09:30:05Z').isoformat()
    '2026-11-20T09:30:05+00:00'
    >>> retrieval_time('2026-11-21T00:30:05+09:00').isoformat()
    '2026-11-20T15:30:05+00:00'
    >>> retrieval_time('2026-11-20 09:30-05:00').isoformat()
    '2026-11-20T14:30:00+00:00'
    >>> retrieval_time('2026-11-20T09:30')
    Traceback (most recent call last):
        ...
    argparse.ArgumentTypeError: 取得日時には時刻とタイムゾーンが必要 (例: 2026-11-20T09:30:00Z)
    >>> retrieval_time('2026-11-20')
    Traceback (most recent call last):
        ...
    argparse.ArgumentTypeError: 取得日時には時刻とタイムゾーンが必要 (例: 2026-11-20T09:30:00Z)
    >>> retrieval_time('2026-02-30T09:30:00Z')
    Traceback (most recent call last):
        ...
    argparse.ArgumentTypeError: 取得日時には時刻とタイムゾーンが必要 (例: 2026-11-20T09:30:00Z)
    >>> retrieval_time('2026-11-20T09:30:00+09:99')
    Traceback (most recent call last):
        ...
    argparse.ArgumentTypeError: 取得日時には時刻とタイムゾーンが必要 (例: 2026-11-20T09:30:00Z)
    """
    try:
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}(?::\d{2})?(?:Z|[+-](?:[01]\d|2[0-3]):[0-5]\d)", value):
            raise ValueError("日時の形が違う")
        parsed = datetime.datetime.fromisoformat(value.replace("Z", "+00:00"))
        return parsed.astimezone(datetime.timezone.utc)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("取得日時には時刻とタイムゾーンが必要 (例: 2026-11-20T09:30:00Z)") from exc


def stale_phrases(name: str, text: str, books: list[tuple[str, str]]) -> list[str]:
    r"""この写しを置くと古くなりうる「写しは無い」の句を、find_stale_absence.py と同じ形の行で返す (2026-12-19・機械層)。

    **なぜ**: 2026-12-19 にドシエと採掘が手で直した古い句 (台帳の外の冊を含む) を 077bd8f8 の木で数えると、38 行のうち少なくとも
    16 行は、句の行の最終更新が写しの日付より前だった (句が先に書かれ、後で写しが置かれた「補い」の型)。その 17 本の写しのうち 16 本は
    この道具の形の頭 (Law:・Articles:) を持つ。置いた時点でどの句が古くなるかを言えば、置いた人がその場で印を書ける。
    find_stale_absence.scan を、置く 1 本に絞って回す (scan の照合は写しごとに独立なので、全数の走査の部分集合と同じ)。

    >>> head = ("Source: https://www.gesetze-im-internet.de/urhg/__54.html\nLaw: Urheberrechtsgesetz (UrhG)\n"
    ...         "Articles: § 54 (1 sections below; 1 lines of verbatim passages, 0 note lines)\n----- begin fetched passages -----\n"
    ...         "===== UrhG § 54 (Vergütungspflicht) =====\n\"Lässt die Art eines Werkes erwarten, …\"\n")
    >>> for x in stale_phrases("2026-12-19-de-urhg-54-snapshot.txt", head, [("J.md", "独の UrhG 54 条の写しは rounds/ に無い。\n")]):
    ...     print(x)
    L1 (J.md): 「写しは rounds/ に無い」 (行は引いていない)
        鍵 de・urhg・54 は写しの file の名と 5 行目「===== UrhG § 54 (Vergütungspflicht) =====」（節は 5〜6 行目・逐語 1 行・注 0 行）に在る —— Articles: § 54 (1 sections below; 1 lines of verbatim passages, 0 note lines)
    >>> stale_phrases("2026-12-19-de-urhg-54-snapshot.txt", head, [("J.md", "UrhG 54 条の写しは無い〔2026-12-19 補い: 在る〕。\n")])
    []

    file の名に条の番号が無い写しは、見出しの行 (e-Gov の漢数字) から鍵を取る —— 置く写しの頭を scan に渡すのはこのため:

    >>> jp = "Law: 民法\n----- begin fetched passages -----\n===== 民法 第二百五十五条 (持分の放棄及び共有者の死亡) =====\n"
    >>> stale_phrases("2026-12-19-jp-co-ownership-share-waiver-snapshot.txt", jp, [("T.md", "日本では民法 255 条 —— 写しは無い。\n")])[1]
    '    鍵 jp・minpo・255 は写しの 3 行目「===== 民法 第二百五十五条 (持分の放棄及び共有者の死亡) =====」（節は見出しだけ・逐語 0 行）'
    """
    import find_stale_absence as fsa
    why: dict = {}
    wins: dict = {}
    out = []
    for lh, book, phrase, _, cited in fsa.scan(books, [name], {name: fsa.heads(text, True)}, why, wins):
        out.append(f"{lh} ({book}): 「{phrase}」 ({'行の別の所で既にこの写しを引いている' if cited else '行は引いていない'})")
        out.extend(f"    {e}" for e in fsa.evidence(why.get((lh, book, phrase, name), []), text, wins.get((lh, book, phrase), "")))
    return out


def main(argv: list[str]) -> int:
    if argv == ["--retrieval-self-test"]:
        import doctest
        result = doctest.testmod()
        print(f"retrieval self-test: {result.attempted - result.failed} passed / {result.failed} failed")
        return int(bool(result.failed))
    if argv == ["--self-test"]:
        import contextlib
        import io
        import tempfile
        from unittest.mock import patch
        for pdf in (None, "pdftotext 24.02"):
            with tempfile.TemporaryDirectory() as d:
                root = Path(d)
                rounds = root / "LICENSES" / "rounds"
                rounds.mkdir(parents=True)
                (root / "docs/files/LICENSES/rounds").mkdir(parents=True)
                (root / "LICENSES/ACD-1.5-DRAFT.txt").write_text("  2.2 Grant.\n", encoding="utf-8")
                # 古くなりうる句の段が main から出ることも見る (配線の確かめ・2026-12-19): 写しの Source の URL を引く「写しは無い」の行
                (root / "LICENSES" / "B.md").write_text("| LH-1 | https://example.org/act の写しは無い |\n", encoding="utf-8")
                body = root / "body.txt"
                # 区切りの見出しは条の記号つき (article_in_heading は裸の数を法典の編番号・制定年と区別するため "Act 20" を条と取らない)
                body.write_text('===== Act §20 (scope) =====\n"The passage from the source."\n', encoding="utf-8")
                args = ["--slug", "source-method", "--law", "Act", "--url", "https://example.org/act",
                        "--articles", "§20", "--by", "reader", "--body", str(body), "--why", "read source",
                        "--clauses", "2.2", "--row", "source", "--who", "law",
                        # #5797 で必須になった取得日時（2026-12-02 の結合で、#5245 の自己検査の fixture に足した）
                        "--retrieved-at", "2026-12-01T00:00:00Z"]
                if pdf:
                    args += ["--pdf-tool", pdf]
                with patch.dict(main.__globals__, ROOT=root, ROUNDS=rounds), \
                        patch("_lib_git_guard.require_unambiguous_origin"), \
                        patch("_lib_rounds_inventory.insert_row", return_value=(rounds / "README.md", 1)), \
                        patch("subprocess.run", return_value=subprocess.CompletedProcess([], 0, "", "")), \
                        contextlib.redirect_stdout(io.StringIO()) as said:
                    code = main(args)
                if "この写しで古くなりうる" not in said.getvalue() or "LH-1 (B.md)" not in said.getvalue():
                    raise SystemExit("self-test failed: 古くなりうる「写しは無い」の句の段が出ない")
                snap = next(rounds.glob("*-snapshot.txt")).read_text(encoding="utf-8")
                mirror = next((root / "docs/files/LICENSES/rounds").glob("*.md")).read_text(encoding="utf-8")
                expected = pdf or "WebFetch"
                if code or expected not in snap or expected not in mirror or (pdf and "WebFetch" in mirror):
                    raise SystemExit("self-test failed: snapshot and mirror disagree on retrieval method")
        import doctest
        result = doctest.testmod()
        if result.failed:
            return 1
        print(f"self-test: {result.attempted + 2} passed")
        return 0
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from _lib_git_guard import require_unambiguous_origin
    require_unambiguous_origin()  # origin/main が古い作業 branch に解決されないこと (2026-11-23)
    ap = argparse.ArgumentParser()
    ap.add_argument("--slug", required=True)
    ap.add_argument("--law", required=True, help="法令の名 (公式の名と番号)")
    ap.add_argument("--url", action="append", type=source_url, required=True,
                    help="取得元の絶対 HTTP(S) URL (空白や改行を含めず、複数の出所は --url を繰り返す)")
    ap.add_argument("--articles", nargs="+", required=True, help="取得した条 (本文の区切りの見出しに在ること)")
    ap.add_argument("--by", required=True, help="取得したセッション (portfolio-30 など)")
    ap.add_argument("--body", required=True, help="条ごとに ===== 見出し ===== で区切った逐語の片のファイル")
    ap.add_argument("--retrieved-at", required=True, type=retrieval_time,
                    help="原資料を取得した日時 (例: 2026-11-20T09:30:00Z / 2026-11-20T18:30:00+09:00)。保存日時ではない")
    ap.add_argument("--why", required=True)
    ap.add_argument("--clauses", nargs="+", required=True,
                    help="この写しを当てる条 (2.2 4.1 …)。既定は作業中の草案の番号。凍結した版の番号なら --clauses-of でその版を名指す")
    ap.add_argument("--clauses-of", default="draft",
                    help="--clauses の番号の版 (draft = 作業中の草案・既定 / 1.4 などの凍結した版)。凍結した版なら、その本文で条を確かめ、"
                         "CLAUSE-MAP-<版>-<草案の版>.tsv が在れば草案の番号を括弧で添える (2026-11-30・7f: 1.4 の番号を渡すと 1.5 を名乗った)")
    ap.add_argument("--pdf-tool", help="法令を PDF から手元で取り出したとき、その道具の名と版 (repo の .github/scripts/pdf_text.py なら \"pdf_text.py (repo)\"・pdftotext 24.02 など)。"
                                       "ヘッダの Retrieved と Form をモデルを通した取得でなく手元の取り出しとして書く")
    ap.add_argument("--row", required=True, help="rounds/README の在庫表の 3 列目")
    ap.add_argument("--who", required=True, help="rounds/README の在庫表の 2 列目 (出所の種類)")
    ap.add_argument("--dry-run", action="store_true")
    o = ap.parse_args(argv)
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", o.slug):
        print("STOP: --slug は英数字で始まるファイル名の部品にする (英数字・.・_・- のみ)")
        return 1
    # --why と --row は mirror と在庫表にそのまま入る。`#N` は不利な事実 (against) の番号として読まれ、PR 番号を書くと Check 460 (k) が
    #   RED になる (2026-11-29・#4369 で踏んだ)。書く前に止める
    hashed = [x for x in re.findall(r"(?<![\w&])#\d+", f"{o.why} {o.row}")]
    if hashed:
        print(f"STOP: --why / --row に `#N` の形の番号がある: {hashed}。PR 番号なら `PR 4320` の形で、不利な事実なら against の番号を確かめてから書く")
        return 1

    # --law / --articles / --why / --row / --who は mirror (docs/files/…) の日本語の文に入る。ハングル・キリル文字などは Check 450 が
    #   止める (2026-12-06・採掘の #8126 で当たった)。原語の名は写しの本文の区切り (rounds/ は 450 の対象外) に在れば足りる —— 書く前に止める
    from _lib_script_ranges import NON_JAPANESE_RE
    odd = sorted({f"--{k}: {ch!r}" for k in ("law", "why", "row", "who", "articles")
                  for v in ([getattr(o, k)] if isinstance(getattr(o, k), str) else getattr(o, k))
                  for ch in NON_JAPANESE_RE.findall(v)})
    if odd:
        print(f"STOP: mirror の文に入る引数に、日本語の文に置けない文字 (Check 450) がある: {odd[:6]}。英語 (ラテン文字) の名で書く —— "
              "原語の名は写しの本文の区切り (rounds/ は Check 450 の対象外) に在れば足りる")
        return 1

    body = Path(o.body).read_text(encoding="utf-8").strip("\n") + "\n"
    heads = DIV.findall(body)
    if not heads:
        print("STOP: 本文に `===== <法令の名> <条> (<見出し>) =====` の区切りが無い")
        return 1
    missing = [a for a in o.articles if not any(article_in_heading(a, h) for h in heads)]
    extra = [h for h in heads if not any(article_in_heading(a, h) for a in o.articles)]
    if missing or extra:
        print(f"STOP: --articles と本文の区切りが合わない —— 挙げたのに区切りが無い: {missing} / 区切りが在るのに挙げていない: {extra}")
        return 1
    parts = DIV.split(body)[2::2]
    quote_lines = [verbatim_line_count(part) for part in parts]
    verb_lines = sum(quote_lines)
    note_lines = note_line_count(body)
    empty = [h for h, count in zip(heads, quote_lines) if not count]
    if empty:
        print(f"STOP: 閉じた非空の逐語の片 (「…」か \"…\") が無い区切り: {empty} —— 道具が要約した条は置かず、外したと Form に書く")
        return 1
    clauses = sorted(set(o.clauses), key=lambda x: tuple(map(int, re.findall(r"\d+", x))))
    # 凍結した版の草案 (1 行目に HAS BEEN FROZEN) は外し、作業中の版を使う (初版は 1.2 の草案を拾った)。
    #   曖昧な草案から先頭を選ぶと Applied to の版を誤って固定するので、書く前に止める。
    try:
        draft = snapshot_draft(ROOT / "LICENSES")
    except (OSError, ValueError) as exc:
        print(f"STOP: {exc}")
        return 1
    dver = draft.name.split("-")[1]
    src = draft if o.clauses_of == "draft" else ROOT / "LICENSES" / f"ACD-{o.clauses_of}.txt"
    if not src.exists():
        print(f"STOP: --clauses-of {o.clauses_of} の本文 ({src.name}) が無い")
        return 1
    dtext = src.read_text(encoding="utf-8").split("-" * 80, 1)[-1]
    unknown = [c for c in clauses if not re.search(r"^  " + re.escape(c) + r" ", dtext, re.M)]
    if unknown:
        print(f"STOP: --clauses の条が {src.name} に無い: {unknown}" + ("" if o.clauses_of != "draft" else
              " (凍結した版の番号なら --clauses-of でその版を名指す)"))
        return 1
    if o.clauses_of == "draft":
        applied = f"ACD-{dver} draft Sections {', '.join(clauses)}"
    else:
        applied = f"ACD-{o.clauses_of} Sections {', '.join(clauses)}"
        mp = ROOT / "LICENSES" / f"CLAUSE-MAP-{o.clauses_of}-{dver}.tsv"
        if mp.exists():
            from renumber_refs import load_map
            to = sorted({re.sub(r"\(.*", "", y) for c in clauses for y in load_map(o.clauses_of, dver).get(c, [])},
                        key=lambda x: tuple(map(int, re.findall(r"\d+", x))))
            applied += f" (ACD-{dver} draft Sections {', '.join(to) if to else '—'})"

    now = datetime.datetime.now(datetime.timezone.utc)
    today = now.strftime("%Y-%m-%d")
    out = ROUNDS / f"{today}-{o.slug}-snapshot.txt"
    if out.exists() or out.is_symlink():
        print(f"STOP: {out.name} は既に在る (同じ日に同じ slug)")
        return 1
    digest = hashlib.sha256(body.encode("utf-8")).hexdigest()
    urls = "\n".join(("Source: " if i == 0 else "        ") + u for i, u in enumerate(o.url))
    text = (f"{urls}\n"
            f"Law: {o.law}\n"
            f"Articles: {', '.join(o.articles)} ({len(heads)} sections below; {verb_lines} lines of verbatim passages, {note_lines} note lines)\n"
            + (f"Retrieved: {o.retrieved_at.strftime('%Y-%m-%d %H:%M:%S')} UTC by {o.by}, from the PDF at the Source, extracted locally with {o.pdf_tool}.\n"
               "Form: NOT A BYTE COPY of the PDF. Passages are the extracted text layer as printed (line breaks joined, running\n"
               "        heads and page numbers dropped); nothing passed through a model. Re-extract and compare before relying on it.\n"
               if o.pdf_tool else
               f"Retrieved: {o.retrieved_at.strftime('%Y-%m-%d %H:%M:%S')} UTC by {o.by}, with the WebFetch tool, one page at a time.\n"
               "Form: NOT A BYTE COPY. The fetch tool returns the text through a model. Only passages it returned as verbatim\n"
               "        quotes are kept; anything it summarised is left out. Re-fetch and compare before relying on the exact wording.\n")
            +
            f"Body-SHA256: {digest} (of this file's text below the rule, not of the official source)\n"
            f"Applied to: {applied}\n\n"
            "WHAT THIS FILE IS NOT. It is not legal advice and not a statement about ACD.\n\n"
            "----- begin fetched passages -----\n" + body)
    lines = text.count("\n")
    if lines > 1000:
        print(f"STOP: {lines} 行で 1,000 行 (Check 365) を越える。条で 2 つに分けて置く")
        return 1
    rel = out.relative_to(ROOT)
    mirror = ROOT / "docs" / "files" / f"{rel}.md"
    if mirror.exists() or mirror.is_symlink():
        print(f"STOP: {mirror.relative_to(ROOT)} は既に在る (既存の裏面を上書きしない)")
        return 1
    if not out.parent.is_dir() or not mirror.parent.is_dir():
        print("STOP: 写しと裏面の出力ディレクトリが両方そろっていない")
        return 1
    acquisition = f"PDF を {o.pdf_tool} で手元抽出した結果" if o.pdf_tool else "WebFetch で取得した結果"
    method = (f"PDF のテキスト層を {o.pdf_tool} で手元抽出し、モデルを通さずに片を置いた" if o.pdf_tool else
              "各条を 1 度ずつ取得し、道具が逐語で返した片だけを置いた")
    doc = (f"---\nfile: {rel}\naudience: ai, human (新卒), 監査人, 第三者全般\nlast-updated: {today}\n"
           f"canonical-ref: LICENSES/rounds/README.md (置き方の規約)\n---\n\n# {rel}\n\n## What\n\n"
           f"{o.law} の {', '.join(o.articles)} を {o.retrieved_at.strftime('%Y-%m-%d %H:%M:%S')} UTC に {acquisition}（{o.by}）。"
           f"この写しは {today} に保存した。バイト単位の写しではない。\n\n"
           f"## Why\n\n{o.why}（当てる条: {applied}）\n\n"
           f"## How\n\n{method}（`add_law_snapshot.py`）。ヘッダに取得の日時 (UTC)・URL・"
           "取得した条・本文の sha256 を書いてある。\n\n## Constraints\n\n写しは道具を通ったもので、片と片の間に語が無いとは保証しない。"
           "法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。\n\n## Change impact\n\nこの写しを引く節（§18 の行・jurisdictions）"
           "を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。\n\n"
           "## Audience-specific notes\n\n- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。\n")
    # 在庫表は年の帯ごとの分冊 (2026-11-23)。差し込みの規則は _lib_rounds_inventory が 1 つだけ持つ
    from _lib_rounds_inventory import insert_row
    row = f"| {today} | {o.who} | {o.row} | `{out.name}` |"
    try:
        inv, at_line = insert_row(ROUNDS, today, row, write=False)
    except ValueError as exc:
        print(f"STOP: 在庫の行を追加できない: {exc}")
        return 1
    print(f"{rel}: {len(heads)} 条・逐語の片 {verb_lines} 行・注記 {note_lines} 行・{lines} 行・本文の sha256 {digest[:16]}…・当てる条 {clauses}")
    print(f"在庫表 ({inv.name}): {row[:100]}… を {at_line} 行目の後へ")
    # この写しで古くなりうる「写しは無い」の句 (2026-12-19・機械層)。置いた人がその場で印を書けるように、dry-run でも出す。止めはしない
    stale = stale_phrases(out.name, text, [(p.name, p.read_text(encoding="utf-8"))
                                           for p in sorted((ROOT / "LICENSES").glob("*.md"))])
    if stale:
        print("この写しで古くなりうる「写しは無い」の句 (find_stale_absence.py の読み・鍵が合った候補であって、誤りの証拠ではない):")
        for x in stale:
            print(f"  {x}")
        print(f"  —— 写しの該当の行を開き、句の言う物 (条・項・段落・判決の語) を逐語で持つかを確かめる。持つなら句の直後に"
              f"〔{today} 補い（<役>）: `rounds/{out.name}` が持つ〕と書く")
    if o.dry_run:
        # 書く前にヘッダ (Retrieved・Form・Applied to) を目で見られるように出す (2026-11-30・7f: 版の名乗りの誤りは書いてから気づいた)
        print(text.split("----- begin fetched passages -----", 1)[0].rstrip())
        print("dry-run: 何も書かない")
        return 0
    inv = None
    try:
        out.write_text(text, encoding="utf-8")
        mirror.write_text(doc, encoding="utf-8")
        inv, _ = insert_row(ROUNDS, today, row)
        # 在庫表の分冊も add する (2026-11-29・d7): 写しと mirror だけを add していたので、在庫表の行が commit から漏れた
        #   (#4348 は在庫表の 3 行を含まずに push し、作業木で回した consistency は緑だった)
        subprocess.run(["git", "add", str(out), str(mirror), str(inv)], cwd=ROOT, check=True)
        subprocess.run([sys.executable, str(ROOT / ".github/scripts/sync_stated_counts.py"), "--apply"], cwd=ROOT, check=True)
        # 同期が書き換えた file は add しない (他の作業と混ざりうる)。未 stage のものを名指す
        left = [p for p in subprocess.run(["git", "diff", "--name-only", "-z"], cwd=ROOT, text=True,
                                          capture_output=True, check=True).stdout.split("\0") if p]
    except (OSError, subprocess.CalledProcessError) as exc:
        print(f"STOP: 写しの作成・stage・件数同期を完了できない: {exc}。途中のファイルと index を確認してから再開する")
        print("途中の成果物は保存したまま (stage 済みのものを含む): "
              + ", ".join(str(p.relative_to(ROOT)) for p in (out, mirror, inv) if p is not None and p.exists()))
        print("派生値の一部も変更されている可能性がある。git diff / git diff --cached を確認し、失敗した後処理を直してから verify する。")
        return 1
    if left:
        print(f"未 stage の変更が残っている (sync_stated_counts の書き換えか、前からの変更): {left} —— 確かめて add してから commit する")
    print("書いた。§18 の行・jurisdictions の段に写しの名を書き、verify を回す")
    return 0


def snapshot_write_selftest_errors() -> list[str]:
    """同期・stage の失敗を成功扱いせず、保存済みの写しを明示する対照。取得や実リポジトリへの書込みはしない。"""
    import contextlib
    import io
    import tempfile
    from unittest.mock import patch
    from _lib_rounds_inventory import HEADER

    bad = []
    for fail, dry, expected in (("", False, 0), ("sync", False, 1), ("stage", False, 1), ("", True, 0)):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            rounds = root / "LICENSES" / "rounds"
            rounds.mkdir(parents=True)
            (root / "docs/files/LICENSES/rounds").mkdir(parents=True)
            (root / "LICENSES/ACD-1.5-DRAFT.txt").write_text("test draft\n" + "-" * 80 + "\n  2.2 Test.\n", encoding="utf-8")
            inventory = rounds / "INVENTORY-2020-onward.md"
            inventory.write_text(HEADER, encoding="utf-8")
            body = root / "body.txt"
            body.write_text('===== Act §203 =====\n"Synthetic test passage."\n', encoding="utf-8")
            calls = []

            def run(args, **kwargs):
                operation = "sync" if any(str(x).endswith("sync_stated_counts.py") for x in args) else "stage" if args[:2] == ["git", "add"] else "diff"
                calls.append(operation)
                rc = 7 if operation == fail else 0
                if rc and kwargs.get("check"):
                    raise subprocess.CalledProcessError(rc, args)
                return subprocess.CompletedProcess(args, rc, "", "synthetic failure" if rc else "")

            args = ["--slug", "selftest-write", "--law", "Synthetic Act", "--url", "https://example.invalid/203", "--articles", "§203",
                    "--by", "offline-selftest", "--body", str(body), "--why", "offline self-test", "--clauses", "2.2",
                    "--row", "offline self-test", "--who", "test",
                    "--retrieved-at", "2026-11-30T00:00:00Z"] + (["--dry-run"] if dry else [])
            output = io.StringIO()
            with patch.multiple(sys.modules[__name__], ROOT=root, ROUNDS=rounds), patch("_lib_git_guard.require_unambiguous_origin"), \
                    patch.object(subprocess, "run", side_effect=run), contextlib.redirect_stdout(output):
                rc = main(args)
            created = list(rounds.glob("*-snapshot.txt"))
            text = output.getvalue()
            if rc != expected or bool(created) == dry:
                bad.append(f"snapshot write self-test: {fail or 'success'}, dry={dry}, rc={rc}, created={len(created)}")
            if fail and ("STOP:" not in text or "途中の成果物" not in text or "書いた。" in text):
                bad.append(f"snapshot failure output: {fail}")
            if fail == "stage" and "sync" in calls:
                bad.append("snapshot stage failure continued to synchronization")
            if dry and (calls or inventory.read_text(encoding="utf-8") != HEADER):
                bad.append("snapshot dry-run changed inventory or ran a write command")
    return bad


if __name__ == "__main__":
    if sys.argv[1:] == ["--note-self-test"]:
        import doctest
        result = doctest.testmod()
        print(f"note self-test: {result.attempted - result.failed} passed / {result.attempted}")
        sys.exit(bool(result.failed))
    if sys.argv[1:] == ["--source-url-self-test"]:
        import doctest
        result = doctest.testmod()
        print(f"snapshot source URL doctest: {result.attempted - result.failed} / {result.attempted} passed")
        sys.exit(bool(result.failed) or result.attempted == 0)
    sys.exit(main(sys.argv[1:]))
