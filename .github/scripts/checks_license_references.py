"""
checks_license_references.py — ドシエが書いた矢印が、指した先に在るかを見る Check
(extracted from checks_license_dossier.py — check.py split track・category "reference resolution").

このモジュールが持つ invariant は 1 つ: **参照は解決する。**

**なぜ切り出したか。** 2026-09-15 に `checks_license_dossier.py` が advisory (800) を越えた。
**圧縮で誤魔化さず、いま触っているクラスタを切り出す**（house pattern）。

**この class の歴史を 1 行で**: 台帳は種類 7（相互参照）を **「機械強制済」と宣言していた**が、
**壊して測ると 7 形のうち 5 形が無防備だった**（`AUDIT-LEDGER.md` §7）。
**宣言と実測の差は、宣言した本人には見えない。**

2026-11-26: 472 の下位部 (472l〜472p・入口の面) を checks_license_entry.py へ移した (advisory の 600 行を越えたため・本文は無改変)。

Check inventory (Check 45 enforces sync with the `# ── N.` sections in run()):
  496. **表の行のセルが見出しの列の数を超えないこと** (BLOCKING・2026-11-08): GFM は見出しより多い
       セルを描かずに捨てる。本文の中のエスケープしない `|` や、列の足りない見出しで、AS-OF の出典の列
       (25 行) や register の Status (#162 / #192) が GitHub 上で消えていた。10 file で 121 行あった。
  494. **表の行が表の中にあること** (BLOCKING・2026-11-07): 行の間に空行が入るか見出しが無いと、GitHub は残りの
       行を `|` の見える段落として描く。`against.md` の 325 行のうち表になっていたのは 57 行だった。
  493. **採用者の受け口のリンクが template へ解決すること** (BLOCKING・2026-11-07): `issues/new?template=X` は
       X が無いと GitHub が黙って空の issue 画面へ落とす。委員会が保留の解除に挙げた「使う・関心を示す」の
       唯一の受け口なので、読み手に見えない形で壊さない。form の必須値と入力欄の基礎構造も見る。
  492. **私信の語の連なりが tree へ戻っていないこと** (BLOCKING・2026-11-07): 第三者との private off-list
       correspondence は本文を公開しない。手の掃引は mirror doc を直して元の script を見落とした。
       本文を持たず hash の一覧だけで、8 語の連なりを見る。
  471. **ドシエが書いた矢印が、指した先に在ること** (BLOCKING・10 面 (a)〜(j)): Check 460 face (k) は `#N` と `E<n>`
       だけを見ていた。2026-09-14 の敵対的検証（主張の種類 7）で**参照記法を数え上げ、
       1 つずつ壊して測った**ところ、**7 形のうち 5 形が誰にも見られていなかった** ——
       `AUDIT-LEDGER.md` はこの種類を「機械強制済」と書いており、**その申告自身が誤りだった。**
       本 Check は**初版で誤検出 0 を実測できた 3 形**から始まった: (a) `rounds/<file>` ——
       **「一次資料はここに在る」という証拠の主張そのもの**で、指した先が無ければ審査者は
       存在しない原文を探しに行く、(b) `B<n>` —— **方針を決めている register の項目** (286 箇所)、
       (c) `Check <N>` —— **実装の最大番号を超える参照は、存在しない機械強制を根拠として示す**
       ことになる (178 箇所)、(d) **`<file>.md` §N.M —— 文書を名指しした節参照** (実測 94 箇所 → **2026-09-28 に 530 組**: 旧実装はフル名としか照合せず、短い名前・リンク形式の参照を読み飛ばしていた。移転漏れ 43 件を是正して射程を広げた)。
       (d) は 2026-09-15 に追加した —— **`review-corpus.md` §1.82 を 4 つの文書が引いていて、
       その節は存在しなかった**（参照を先に書いて本体を書かなかった）。**読み手は「そこに根拠が
       ある」と読んで探しに行く。** **(e)・2026-09-15**: **文書を名指ししない**裸の `§N.M` —— 当初は「文脈でしか決まらない」と
       して Check にしなかったが、解決先（条項 / その file 自身の節 / 提出パケットの節 / 4 file の
       §1.xx 共有採番）を列挙すると残りは 18 箇所で、1 箇所が実欠陥だった。
       **(f)・2026-09-15**: §1.xx の共有採番が file 間で衝突しないこと（解決はするのに別の節へ着く）。
       **(g)・2026-09-22**: (c) の走査範囲を規範層（check-map / runbook / CLAUDE.md / mirror）へ広げる。
       **残る 1 形だけを Check にしない**: 裸の `` `file.md` ``（1,061 箇所・リポジトリ外や仮称を含み
       意味の判断が要る）。**ここに穴が残ることは台帳の種類 7 に書いてある。**
       **(j)・2026-11-01**: 同じ文書の中で `## ` 見出しが重複しないこと（`###` の定型小見出しは対象外）。
       **(i)・2026-09-25**: 英語で書いた英字節参照 `section B.2` —— face (e) は `§` 付きしか見ず、
       SPDX 提出文が存在しない「section B.2 above」を指していたのを素通りした。
       **(h)・2026-09-24**: 他文書を行番号（`` `file.md` L123 ``）で指さないこと —— 行番号は書いた日の
       位置でしかなく、確定手順の表が 11 箇所中 9 箇所で既に別の行を指していた。
       **471l (ADVISORY)・2026-12-01**: markdown の行への link（`](rounds/<file>.txt#L12-L14)`）の行の範囲が対象の file に在ること、
       同じ行で link の直前の `*"…"*` の頭 40 字が、link の行（±1 行）に在ること。(h) と違い、byte が動かない写し（rounds/）の
       行への link は腐らないので許す —— 誤りは書いた日の打ち間違いだけで、それを捕まえる。2026-12-01 の main で link 93・
       引用との組 62・外れ 0（ChatGPT の link の PR が 1 日 60 本ほど足していた）。統合の判断で ADVISORY。
       逆側: 引用の頭で見るので、省略（…）で始めた引用や、行をまたぐ引用の後半を指す link は外れと読む（いまの 62 に 0）。
       2026-12-03: 引用の中の強調（`**…**`）は我々が足した印で写しに無いので、鍵を作る前に外す（`_quote_key471l`）——
       objection-map の 2 件（Fontana 氏・Mulan の勧告）が、写しの行は正しいのに外れと出ていた（ドシエの報告）。

       **471m (ADVISORY)・2026-12-03**: 「ACD-1.N-CHANGELIST(-K).md の議題 M」と冊と議題を並べた名指しが、その議題の行
       (`| 日付 | M.`) か「議題 M」を含む見出しを持つ冊を指すこと (`_lib_agenda_refs.py`)。合議の記録の冊が分かれるたびに古くなる。"""

import re
from _lib_markdown_fences import visible_fence_lines, fence_regressions
import sys

from _lib_license_tables import table_cells as _table_cells, delimiter_matches as _table_delimiter_matches


class _FaceTagged471(list):
    """471 の誤りへ face のラベル "(x)" を付ける (2026-11-04)。face は append を呼んだ行の直前にある
    `# (x)` で決まる (字下げは face ごとに違うので問わない)。probe は "Check 471 (x)" と名乗る mutation を
    そのラベルで帰属するので、ラベルが無いと 471 の face 名つき mutation 6 件が MISATTRIBUTED になる。"""
    _faces = [(_i, _m.group(1)) for _i, _m in (
        (_i, re.match(r"^\s+# \(([a-z])\)", _l)) for _i, _l in enumerate(open(__file__, encoding="utf-8"), 1)) if _m]

    def append(self, msg):
        _ln = sys._getframe(1).f_lineno
        _face = next((_f for _i, _f in reversed(self._faces) if _i < _ln), None)
        super().append(f"({_face}) {msg}" if _face and not str(msg).startswith(f"({_face})") else msg)

# **`Check <N>` 参照の単一の読み取り口**（face (c) と face (g) が共有する）。
# **並びの 2 番目以降まで取るのが要点** ——先頭だけ見る実装は、この repo で
# 最も普通の書き方（`Check 45 / 70 / 105`）の大半を検証しない。
_CHECKREF471 = re.compile(r"\bChecks?\s+(\d{1,4})((?:\s*[/,、・]\s*\d{1,4})+)?")


def _checknums471(m):
    """マッチから、先頭と並びの残り全部の番号を返す."""
    nums = [int(m.group(1))]
    if m.group(2):
        nums += [int(x) for x in re.findall(r"\d{1,4}", m.group(2))]
    return nums


def _line_span471l(text, first, last):
    """実在する 1-based の行範囲と前後 1 行。終端改行は余分な行を作らない。"""
    lines = [line.removesuffix("\r") for line in text.split("\n")]
    if lines[-1] == "":
        lines.pop()
    if not 1 <= first <= last <= len(lines):
        return len(lines), None
    return len(lines), lines[max(0, first - 2):last + 1]


def _line_span_regressions471l():
    """最初・最後・空行・末尾改行・CRLF の正負対照を実際の範囲読取へ渡す。"""
    cases = [("one\ntwo\n", 0, 1, 2, None), ("one\ntwo\n", 1, 3, 2, None),
             ("one\ntwo\n", 3, 3, 2, None), ("one\ntwo\n", 2, 1, 2, None),
             ("", 1, 1, 0, None), ("one\ntwo\n", 1, 1, 2, ["one", "two"]),
             ("one\ntwo", 2, 2, 2, ["one", "two"]),
             ("one\n\n", 2, 2, 2, ["one", ""]),
             ("one\r\ntwo\r\n", 2, 2, 2, ["one", "two"]),
             ("one\ftwo\n", 2, 2, 1, None),
             ("one\u2028two\n", 2, 2, 1, None),
             ("one\ntwo\nthree\nfour\nfive\n", 3, 3, 5, ["two", "three", "four"])]
    return [f"行範囲対照 {i}" for i, (text, first, last, count, span) in enumerate(cases, 1)
            if _line_span471l(text, first, last) != (count, span)]


def _norm471l(text):
    """NFKC・空白の畳み込み・小文字。引用と写しの行の両側に同じ形で当てる。"""
    import unicodedata
    return re.sub(r"\s+", " ", unicodedata.normalize("NFKC", text)).strip().lower()


def _quote_key471l(quote):
    """引用の頭 40 字の鍵。引用の中の強調 (`**…**`) は我々が足した印で写しに無いので、比べる前に外す
    (2026-12-03: objection-map の Fontana 氏・Mulan の勧告の 2 件が、写しの行は正しいのに外れと出た)。"""
    return _norm471l(quote.replace("**", ""))[:40].rstrip(".…")


def _last_quote471l(line, link_start):
    """link の直前の引用 (*"…"*)。直前の引用が 12 字未満なら None (照らさない)。

    2026-12-09 (採掘): 初版は 12 字以上の引用だけを拾い、直前の短い引用 (against-2.md:135 の *"up front"*・8 字) を飛ばして、同じ行の
    前の別の人の長い引用をその link の写しに当て、偽の warning を出した。短い引用は鍵が弱いので照らさないが、前の引用へも戻らない。"""
    quotes = [q.group(1) for q in re.finditer(r'\*"([^"]+)"\*', line) if q.end() <= link_start]
    return quotes[-1] if quotes and len(quotes[-1]) >= 12 else None


def _quote_key_regressions471l():
    """強調つきの引用が正しい行で一致し、別の行では一致しないことの正負対照。"""
    cases = [("The OSI **does not currently have a process for de-listing** licenses",
              "OSI approval. The OSI does not currently have a process for de-listing\nlicenses, and", True),
             ("as open culture licenses, are **not appropriate for OSI approval**",
              "the licenses, as       open culture licenses, are not appropriate", True),
             ("The OSI **does not currently have a process for de-listing** licenses",
              "form of encouragement of Michael Tiemann to promote the license", False),
             ("plain quote without emphasis here", "a plain quote without emphasis here", True)]
    out = [f"引用の鍵の対照 {i}" for i, (quote, span, want) in enumerate(cases, 1)
           if (_quote_key471l(quote) in _norm471l(span.replace("\n", " "))) != want]
    # 直前の引用が短いなら前の長い引用へ戻らない (2026-12-09・against-2.md:135 の形)
    line = ('A: *"This AI-written correspondence was not reviewed"* ([x](a.txt#L26-L28)); B wants it *"up front"* '
            '([y](b.txt#L28-L28)).')
    if _last_quote471l(line, line.index("([y]")) is not None:
        out.append("直前の短い引用を飛ばして前の長い引用を当てた")
    if _last_quote471l(line, line.index("([x]")) != "This AI-written correspondence was not reviewed":
        out.append("直前の長い引用を拾わない")
    return out


def _duplicate_heads471j(text):
    """H2 の同一文言、または同じ節番号の別名を重複として返す。日付・番号の範囲は節 ID にしない。"""
    seen, duplicates = set(), set()
    for line in text.splitlines():
        if not line.startswith("## "):
            continue
        number = re.match(r"^## +\** *§? *((?:\d+|[A-Z]\.\d+)(?:\.\d+)*[a-z]{0,2}|[A-Z](?=\.))(?:\.(?![0-9.])|[ \t．　])", line)
        key = "§" + number.group(1) if number else line.rstrip()
        if key in seen:
            duplicates.add(key)
        seen.add(key)
    return sorted(duplicates)


def _head_regressions471j():
    """文言が異なる同じ番号と、正当な別番号・日付・定型小見出しを対照する。"""
    cases = [("## 9. France\n## 9. Germany", ["§9"]),
             ("## 2.3 First\n## 2.3 Second", ["§2.3"]),
             ("## A. First\n## A. Second", ["§A"]),
             ("## B.1 First\n## B.1 Second", ["§B.1"]),
             ("## **9. First**\n## §9. Second", ["§9"]),
             ("## Status\n## Status  ", ["## Status"]),
             ("## 9. First\n## 10. Second\n### Repeated\n### Repeated", []),
             ("## 2026-09-25 First\n## 2026-10-25 Second", []),
             ("## 1. First\n## 1.45〜1.50 moved\n## 1.450 Separate", []),
             ("## The first\n## The second\n## A first look\n## A second look", [])]
    return [f"見出し対照 {i}" for i, (text, expected) in enumerate(cases, 1)
            if _duplicate_heads471j(text) != expected]


def run(ctx):
    """Run the reference-resolution Checks. ctx carries shared check()/ROOT by reference."""
    ROOT = ctx.ROOT
    check = ctx.check
    # ── 494. 表の行が表の中にあること (BLOCKING) ───────────────────────────────────────────
    #   どの Check も本文の文字列を読むので、描画が崩れても緑のままだった。審査者は描画された形を読む。
    _orphans494 = fence_regressions()
    for _p494 in [*sorted((ROOT / "LICENSES").glob("*.md")), ROOT / "README.md"]:
        _l494 = visible_fence_lines(_p494.read_text(encoding="utf-8"))
        for _i494, _r494 in enumerate(_l494):
            _next494 = _l494[_i494 + 1] if _i494 + 1 < len(_l494) else ""
            _prev494 = _l494[_i494 - 1] if _i494 else ""
            _after_header494 = (_i494 > 1 and _l494[_i494 - 2].startswith("|")
                                and _table_delimiter_matches(_l494[_i494 - 2], _prev494))
            if (_r494.startswith("|") and _r494.rstrip().endswith("|")
                    and not (_prev494.startswith("|") or _after_header494)
                    and not _table_delimiter_matches(_r494, _next494)):
                _orphans494.append(f"{_p494.name}:{_i494 + 1}")
    check(
        not _orphans494,
        "Check 494: LICENSES/*.md と README の表の行がすべて表の中にある",
        f"Check 494: 正しい見出し・区切り行を持たない表の行がある: {_orphans494[:8]}。空行や区切り行の列数・形を直す。GitHub は `|` の見える段落として描く",
        blocking=True,
    )

    # ── 496. 表の行のセルが見出しの列の数を超えないこと (BLOCKING) ───────────────────────────
    #   GFM は見出しより多いセルを描かずに捨て、少なければ空のセルを足す。本文の `|` (コードの中も) は
    #   `\|` と書かないと列を分ける。Check 494 は行が表の中にあるかしか見ず、セルの数は見ていなかった。
    def _cells496(_row):
        return len(_table_cells(_row))
    _wide496, _rows496, _code496 = [], 0, []
    for _p496 in [*sorted((ROOT / "LICENSES").glob("*.md")), *sorted((ROOT / "docs" / "architecture").glob("*.md")),
                  ROOT / "README.md", ROOT / "CLAUDE.md", ROOT / "AI2AI.md"]:
        _l496 = visible_fence_lines(_p496.read_text(encoding="utf-8"))
        _i496 = 0
        while _i496 < len(_l496):
            if (_l496[_i496].startswith("|") and _i496 + 1 < len(_l496)
                    and re.match(r"^\|?\s*:?-+", _l496[_i496 + 1])):
                _h496 = _cells496(_l496[_i496])
                if not _table_delimiter_matches(_l496[_i496], _l496[_i496 + 1]):
                    _wide496.append(f"{_p496.name}:{_i496 + 2} (区切り行の形か列数が不正)")
                _j496 = _i496 + 2
                while _j496 < len(_l496) and _l496[_j496].startswith("|"):
                    _rows496 += 1
                    if _cells496(_l496[_j496]) > _h496:
                        _wide496.append(f"{_p496.name}:{_j496 + 1} ({_cells496(_l496[_j496])}>{_h496})")
                    # 496b: 数が見出しを超えなくても、コードの中の `|` は列を分け、セルの中身を途中で切る
                    for _cs496 in re.finditer(r"(`+)(.+?)(?<!`)\1(?!`)", _l496[_j496]):
                        if re.search(r"(?<!\\)\|", _cs496.group(2)):
                            _code496.append(f"{_p496.name}:{_j496 + 1} {_cs496.group(0)[:40]}")
                    _j496 += 1
                _i496 = _j496
            else:
                _i496 += 1
    check(
        _rows496 > 1000 and not _wide496,
        f"Check 496: 表の {_rows496} 行が見出しの列の数を超えない",
        (f"Check 496: 区切り行の形・列数が不正か、見出しより多いセルを持つ表の行がある: {_wide496[:8] or '表の行が読めない'}。"
         "GFM は超えた分を描かずに捨てる。本文の `|` は `\\|` と書き、列が足りないなら見出しに列を足す"),
        blocking=True,
    )
    check(
        not _code496,
        "Check 496b: 表の行のコードの中に `\\|` でない `|` が無い",
        (f"Check 496b: 表の行のコードの中に素の `|` がある: {_code496[:8]}。GFM はセルを先に分けるので、"
         "数が見出しを超えなくてもセルの中身がそこで切れる (map の 475 の行がそうだった)。`\\|` と書く"),
        blocking=True,
    )

    # ── 492. 私信の語の連なりが tree へ戻っていないこと (BLOCKING) ──────────────────────────
    #   第三者との private off-list correspondence は本文を公開しない。hash の一覧だけを持ち、8 語の連なりが
    #   当たった file を出す。誤りの文に本文を出さない (ログも公開される)。
    import build_private_phrase_hashes as _pp492
    from _lib_private_scan_probe import private_scan_selftest_errors
    _keys492, _hits492, _error492 = set(), {}, ""
    try:
        _keys492 = _pp492.read_hashes(ROOT)
        _hits492 = _pp492.tree_hits(ROOT, _keys492)
    except (OSError, UnicodeError, ValueError) as _exc492:
        # UnicodeDecodeError 等の本文には入力の byte が含まれ得るので、型名だけを出す。
        _error492 = type(_exc492).__name__
    _probe492 = list(_pp492.inventory_selftest()) + list(private_scan_selftest_errors())
    check(
        not _error492 and not _probe492 and len(_keys492) >= 100 and not _hits492,
        f"Check 492: 私信の語の連なり {len(_keys492)} 件が走査対象の file に無い",
        (f"Check 492: 私信の検査を確認できない: {_error492 or _probe492 or _hits492 or '有効な hash が100件未満'}。"
         "逐語を要約へ置き換えよ。steward 本人の文や公開の文に当たったのなら build_private_phrase_hashes.py の除外を確かめる"),
        blocking=True,
    )

    # ── 493. 採用者の受け口のリンクが template へ解決すること (BLOCKING) ───────────────────
    from _lib_issue_form_schema import issue_form_problems, issue_form_regressions
    from _lib_issue_templates import issue_template_examples, issue_template_problems
    _forms493 = ROOT / ".github" / "ISSUE_TEMPLATE"
    # query の先頭とファイル名の prefix だけで選ばない。%2E 以後が欠けた値や、
    # template 以外の parameter が先に在る URL は、正規表現の部分読取で誤判定していた。
    _n493, _bad493 = issue_template_problems(_forms493, [
        (_p493.name, _p493.read_text(encoding="utf-8"))
        for _p493 in [ROOT / "README.md", *sorted((ROOT / "LICENSES").glob("*.md"))]])
    _probe_n493, _probe_bad493 = issue_template_examples()
    if _probe_bad493:
        _bad493.append(f"template query の自己対照 {_probe_n493} 条件が壊れた: {_probe_bad493}")
    for _t in sorted(_forms493.glob("*.yml")):
        _bad493 += [f"{_t.name}: {_why}" for _why in issue_form_problems(_t.read_text(encoding="utf-8"))]
    _bad493 += issue_form_regressions()
    check(
        _n493 >= 2 and not _bad493,
        f"Check 493: 採用者の受け口のリンク {_n493} 件が template へ解決する",
        f"Check 493: 採用者の受け口が壊れている: {_bad493 or 'リンクが無い'}。GitHub は黙って空の issue 画面へ落とす",
        blocking=True,
    )

    # ── 471. ドシエ内の参照記法が解決すること (BLOCKING) ──────────────────────────────────
    # **Check 460 face (k) は `#N` と `E<n>` だけを見ていた。** 2026-09-14 の敵対的検証
    # （主張の種類 7）で**ドシエの参照記法を数え上げ、1 つずつ壊して測った**ところ、
    # **7 形のうち 5 形が誰にも見られていなかった** —— 台帳はこの種類を「機械強制済」と
    # 書いており、**その申告自身が誤りだった。**
    #
    # 本 Check はそのうち**誤検出 0 を実測できた 3 形**を受け持つ:
    #   (a) `rounds/<file>` —— **ドシエの証拠の主張そのもの**（「一次資料は rounds/ に在る」）。
    #       指した先が無ければ、審査者は**存在しない原文を探しに行く**。
    #   (b) `B<n>` —— bottleneck register の項目 (286 箇所)。register は**方針を決めている
    #       文書**なので、番号が動いたときに黙って別の項目を指すのが最も高くつく。
    #   (c) `Check <N>` —— リポジトリの Check 番号 (178 箇所)。実装の最大番号を超える参照は、
    #       **存在しない機械強制を根拠として示している**ことになる。
    #
    # **残る 2 形は Check にしない**（意味の判断が要るため。#977 / #1212 と同じ）:
    # 裸の `` `file.md` `` (1,061 箇所・リポジトリ外や仮称も含む) と、
    # ドシエ内部の `§N.M` (2,024 箇所・どの文書の節かは文脈でしか決まらない)。
    # **ここに穴が残ることは `AUDIT-LEDGER.md` の種類 7 に書いてある。**
    _lic471 = ROOT / "LICENSES"
    _rounds471 = _lic471 / "rounds"
    if _rounds471.is_dir():
        _have471 = {_p.name for _p in _rounds471.iterdir() if _p.is_file()}
        _reg471 = _lic471 / "ACD-OSI-BOTTLENECKS.md"
        from _lib_bottleneck_targets import bottleneck_targets, bottleneck_target_selftest_errors
        _ids471, _regbad471 = bottleneck_targets(_reg471.read_text(encoding="utf-8") if _reg471.is_file() else '')
        _regbad471 += bottleneck_target_selftest_errors()
        # 最大 Check 番号は**実装から導出する**（決め打ちは Check を足すたび stale になる）。
        _max471 = 0
        _scripts471 = ROOT / ".github" / "scripts"
        for _cf471 in sorted(_scripts471.glob("checks_*.py")) + [_scripts471 / "check_repository_consistency.py"]:
            if _cf471.exists():
                for _m471 in re.finditer(r"# \u2500\u2500 (\d{1,3})[a-z]?\.", _cf471.read_text(encoding="utf-8")):
                    _max471 = max(_max471, int(_m471.group(1)))

        def _expand471(_s):
            # `rounds/…-{discuss,review}-…txt` のような brace 記法を展開する。
            # **展開せずに数えると、正しい参照を「解決しない」と報告する**（実測 1 件）。
            _m = re.search(r"\{([^}]*)\}", _s)
            if not _m:
                return [_s]
            return [_x for _alt in _m.group(1).split(",")
                    for _x in _expand471(_s[:_m.start()] + _alt + _s[_m.end():])]

        # 各ドシエ file が実際に持つ節 id（見出しの先頭の番号 / 英字ラベル）
        _heads471 = {}
        for _hf471 in sorted(_lic471.glob("*.md")) + sorted(_rounds471.glob("*.md")):
            _ids471h = set()
            for _hl471 in _hf471.read_text(encoding="utf-8").split("\n"):
                _mh471 = re.match(r"^#{1,6}\s+([0-9]+(?:\.[0-9]+)*[a-z]{0,2})\b", _hl471)
                if _mh471:
                    _ids471h.add(_mh471.group(1))
                _mh471b = re.match(r"^#{1,6}\s+\u00a7?\s*([A-Z](?:\.[0-9]+)*)\b", _hl471)
                if _mh471b:
                    _ids471h.add(_mh471b.group(1))
                # 見出しが複数の節をまとめる形（`### §10 / §11 —— …`）は、その全部を節として持つ。
                # **先頭だけ見る実装は、`review-responses-clauses.md` §11 を「実在しない」と誤判定した**（2026-09-28 実測）。
                if _hl471.startswith("#"):
                    for _mh471c in re.finditer(r"\u00a7\s?([0-9]+(?:\.[0-9]+)*[a-z]{0,2})(?![0-9.])", _hl471.split("\u2014\u2014")[0]):
                        _ids471h.add(_mh471c.group(1))
            _heads471[_hf471.name] = _ids471h

        # 各 file の見出し番号（`## 1.49 …` / `### B.0 …` / `#### 1.70b …`）
        _head471re = re.compile(
            r"^#{1,6}\s+\**\s*\u00a7?\s*([0-9]+(?:\.[0-9]+)*[a-z]{0,2}|[A-Z](?:\.[0-9]+)*[a-z]{0,2})[ .\uff0e\u3000]")
        _headnum471 = {}
        for _hf471 in sorted(_lic471.glob("*.md")):
            _s471 = set()
            for _hl471 in _hf471.read_text(encoding="utf-8").split("\n"):
                _mh471 = _head471re.match(_hl471)
                if _mh471:
                    _s471.add(_mh471.group(1))
            _headnum471[_hf471.name] = _s471
        _allnum471 = set().union(*_headnum471.values()) if _headnum471 else set()
        # ライセンス条項 id（凍結本文から導出）
        _clause471 = set()
        _txt471 = _lic471 / "ACD-1.0.txt"
        if _txt471.exists():
            for _cl471 in _txt471.read_text(encoding="utf-8").split("\n"):
                _mc471 = re.match(r"^  (\d{1,2}\.\d{1,2})\s", _cl471)
                if _mc471:
                    _clause471.add(_mc471.group(1))
                _mc471b = re.match(r"(\d{1,2})\.\s+[A-Z]", _cl471)
                if _mc471b:
                    _clause471.add(_mc471b.group(1))
        # 版を名に持つ文書 (ACD-1.5-CHANGELIST・逐条・試作) の裸の §N.M は、その版の条にも解決する (2026-11-24・議題 16: 1.5 は番号を
        #   総替えし、1.0 に無い §1.12・§10.6 などを持つ。1.4 までは番号が 1.0 と続いていたので 1.0 の条だけで足りていた)
        _verclause471 = {}
        for _vt471 in sorted(_lic471.glob("ACD-1.*.txt")):
            _vm471 = re.match(r"ACD-(1\.\d+)(?:-DRAFT)?\.txt$", _vt471.name)
            if _vm471:
                _verclause471.setdefault(_vm471.group(1), set()).update(
                    re.findall(r"(?m)^  (\d{1,2}\.\d{1,2})\s", _vt471.read_text(encoding="utf-8")))
        # 想定問答の Q 番号（`\u00a731` / `\u00a732` はこの Q を指す記法として使われている）
        _qnum471 = set()
        for _qf471 in sorted(_lic471.glob("ACD-1.0.review-responses*.md")):
            _qnum471 |= set(re.findall(r"^#{1,6}\s+Q(\d+)[a-z]?\.",
                                       _qf471.read_text(encoding="utf-8"), re.M))
        _bare471 = re.compile(
            r"\u00a7\s?([0-9]+(?:\.[0-9]+)*[a-z]{0,2}|[A-Z](?:\.[0-9]+)*[a-z]{0,2})(?![0-9a-zA-Z.])")
        _named471 = re.compile(r"`[A-Za-z0-9._\-]+\.md`\s*(?:\u306e)?\s*$")

        _bad471 = _FaceTagged471(f"(b) {problem}" for problem in _regbad471)
        # (d) 名指し先が無い形と、表示名と相対リンクが別の文書を指す形も合成で照らす。
        from _lib_named_references import named_reference_examples, named_section_problems
        _named_count471, _named_errors471 = named_reference_examples()
        if _named_errors471:
            _bad471.append(f"名指し参照の自己対照 {_named_count471} 条件が壊れた: {_named_errors471}")
        _files471 = sorted(_lic471.glob("*.md")) + sorted((ROOT / "docs" / "files" / "LICENSES").glob("*.md"))
        # [2026-09-29] 系列の節番号集合はファイルにも行にも依存しないので、行ループの外で 1 回だけ作る。
        # 旧実装は行ごとに glob + sorted を回しており、1 回の gate で glob が約 69 万回呼ばれて
        # gate 全体の約 3 割を占めていた (週次 probe は mutation ごとに gate を回すので、その分が全件に乗る)。
        _series471 = set()
        # **2026-09-24: 決め打ちの 5 file から導出へ。** face (f) は 09-19 に導出へ直したが
        # この (e) は残っていた ——**同じ系列を見る 2 つの face が別の file 集合を見ていた。**
        # 分割で生まれた `review-venue.md` の節を指す裸の参照が、ここだけで未解決になる。
        for _sf471 in sorted(_p.name for _p in _lic471.glob("ACD-1.0.*.md")):
            _series471 |= _headnum471.get(_sf471, set())
        _pack471 = (_headnum471.get("ACD-1.0.submission.md", set())
                    | _headnum471.get("ACD-1.0.submission-reference.md", set()))
        for _f471 in _files471:
            for _i471, _l471 in enumerate(_f471.read_text(encoding="utf-8").split("\n"), 1):
                # (a) rounds/ —— 拡張子で終端を決める。**行の折り返しや省略記号 (…) を
                # 終端と見なすと、正しい参照を誤検出する**（実測 2 件）。
                for _m471 in re.finditer(r"rounds/([0-9][A-Za-z0-9._\-{},]+\.(?:txt|md))", _l471):
                    for _cand471 in _expand471(_m471.group(1)):
                        if _cand471 not in _have471:
                            _bad471.append(f"{_f471.name}:{_i471} `rounds/{_cand471}` が実在しない")
                # (b) B<n>
                if _ids471:
                    for _m471 in re.finditer(r"(?<![A-Za-z0-9])B(\d{1,2})(?![0-9A-Za-z])", _l471):
                        if "B" + _m471.group(1) not in _ids471:
                            _bad471.append(f"{_f471.name}:{_i471} `B{_m471.group(1)}` が register の項目に解決しない")
                # (d) `<file>.md` §N.M —— **文書を名指しした節参照。** 2026-09-15 に実測したところ
                # **`review-corpus.md` §1.82 を 4 つの文書が引いていて、その節は存在しなかった**
                # （参照を先に書いて本体を書かなかった）。**読み手は「そこに根拠がある」と読んで
                # 探しに行く。** ドシエ内部の裸の `§N.M`（どの文書の節かが文脈でしか決まらない）は
                # 依然 Check にしないが、**文書を名指しした形は曖昧さが無い**（実測 94 件・誤検出 0）。
                # **2026-09-28: 射程を 94 → 457 組へ。** 旧実装は見出し辞書のキー（フル名
                # `ACD-1.0.review-precedents.md`）と一致する参照しか見ず、ドシエで普通の書き方である
                # **短い名前（`review-precedents.md`）の参照を全部黙って読み飛ばしていた**。docstring の
                # 「実測 94 箇所」はフル名の分だけで、**分割で節が移ったあとに旧 file 名のまま残った参照が
                # 43 件**（comparison → review-precedents → reviewer-positions の二段移転を含む）あった。
                # リンク形式 `` [`x.md`](x.md) §N `` も同じく射程外だった。
                for _problem471 in named_section_problems(_l471, _f471, _lic471, _heads471, _clause471):
                    _bad471.append(f"{_f471.name}:{_i471} {_problem471}")
                # (e) **裸の `§N.M`** —— 文書を名指ししない節参照 (実測 3,190 箇所)。
                # **2026-09-14 には「文脈でしか決まらないので Check にしない」と書いた。
                # その判断は、記法を 1 つの形として見ていたから出た。** 実際には
                # **解決先を列挙できる**: ライセンス条項 / その file 自身の節 / 提出パケットの
                # §1b・§4c 等 / **4 file に分かれた §1.xx の共有採番**（comparison・
                # review-precedents・review-corpus・reviewer-positions）。**列挙すると残りは 18 箇所**で、
                # **そのうち 17 は正当**（`§X` `§N` の placeholder / `§1.4x` の wildcard /
                # 外国法の条番号 `§365` `§309` / 想定問答の `§31` `§32` = Q 記法）。
                # **残る 1 箇所が実欠陥だった** —— どこにも存在しない `§27` を「失敗」として引いていた。
                # **一般形: 「機械で判定できない」と結論する前に、その形が単一の形かを見る。**
                for _m471 in _bare471.finditer(_l471):
                    _sid471 = _m471.group(1)
                    if _named471.search(_l471[:_m471.start()]):
                        continue                                  # face (d) の射程
                    if re.fullmatch(r"[A-Za-z]|\d+\.\d*[a-z]{1,2}", _sid471):
                        continue                                  # placeholder / wildcard
                    if re.fullmatch(r"\d{3,}", _sid471):
                        continue                                  # 外国法の条番号
                    # 2 桁以下の外国法の条は、隣に法令名があるときだけ (UrhG §42 / § 31a UrhG・2026-11-08 aa の依頼)。
                    #   無条件に免除すると、どこにも無い `\u00a727` のような実欠陥を素通しする。
                    if (re.search(r"(?:UrhG|BGB|UWG|CPI|LPI|CDPA|LDA|U\.S\.C\.|USC|\u8457\u4f5c\u6a29\u6cd5)\s*$", _l471[max(0, _m471.start() - 16):_m471.start()])
                            or re.match(r"\s*(?:Abs\.\s*\d+\s*)?(?:UrhG|BGB|UWG|CPI|LPI|CDPA|LDA)\b", _l471[_m471.end():])):
                        continue
                    # 想定問答の Q 記法（`\u00a731` = Q31）。**行が想定問答を名指ししているときだけ**認める ——
                    # **無条件に認めると、Q27 が在るせいで実欠陥の `\u00a727` が黙って解決してしまう**
                    # （初版で実際にそうなり、動機となった欠陥を gate が素通しした）。
                    if _sid471 in _qnum471 and (
                            re.search(r"\u60f3\u5b9a\u554f\u7b54|\u5206\u518a|review-responses", _l471)
                            or "review-responses" in _f471.name):
                        continue
                    _own471 = re.match(r"ACD-(1\.\d+)[.-]", _f471.name)
                    # 版を名に持たない文書 (SELF-AUDIT・実務家への問い) は、同じ行で版を名乗る引用だけを、その版の条に解決する
                    #   (2026-11-24・59 の依頼: 「1.5 草案の §1.12」が「どの文書の節にも解決しない」と止まり、§ を外して避けていた)
                    _ln471 = {f"1.{_a or _b}" for _a, _b in
                              re.findall(r"ACD-1\.([1-9])(?!\d)|(?<![\d.§])1\.([1-9])\s*(?:草案|draft|の\s*§|§)", _l471[:_m471.end()])}
                    if (_sid471 in _clause471 or _sid471 in _headnum471.get(_f471.name, set())
                            or (_own471 and _sid471 in _verclause471.get(_own471.group(1), set()))
                            or any(_sid471 in _verclause471.get(_v, set()) for _v in _ln471)
                            or _sid471 in _pack471 or _sid471 in _series471
                            or _sid471 in _allnum471):
                        continue
                    _bad471.append(f"{_f471.name}:{_i471} `\u00a7{_sid471}` \u306f\u3069\u306e\u6587\u66f8\u306e\u7bc0\u306b\u3082\u89e3\u6c7a\u3057\u306a\u3044")
                # (i) **英語で書いた英字節参照 `section B.2`**（2026-09-25）。face (e) は `\u00a7` で
                # 始まる形しか見ておらず、**SPDX 提出文 §C が「section B.2 above」と存在しない節を
                # 指していたのを素通りした**（比較は分割時に `submission-reference.md` §2 へ移っていた）。
                # 英字の節（A.0 / B.0 / E.1 …）は提出パケットにしか無いので、解決先はその 2 file の見出し。
                # **数字の `Section 8.4` はライセンス条項を指すので対象外**（英字 1 文字で始まる形だけを見る）。
                for _m471 in re.finditer(r"\b[Ss]ection\s+([A-Z]\.[0-9]+[a-z]{0,2})\b", _l471):
                    if _m471.group(1) not in _pack471:
                        _bad471.append(
                            f"{_f471.name}:{_i471} `section {_m471.group(1)}` \u306f\u63d0\u51fa\u30d1\u30b1\u30c3\u30c8\u306e\u7bc0\u306b\u89e3\u6c7a\u3057\u306a\u3044")
                # (c) Check <N> / Checks <N> / 番号の並び
                # ⚠ **2026-09-22 に 3 つの穴を実測で塞いだ**（別記法で殴って RED を確かめる掃引）:
                #   (1) **複数形 `Checks N`** ——素通りしていた。実使用 3 箇所で、**うち 1 つは
                #       入口ページ `REVIEWERS.md` の「Checks 444, 460」**である。
                #   (2) **並びの 2 番目以降** ——スラッシュ・カンマ・読点で番号を並べた形は、
                #       **先頭しか検証されていなかった**（2 番目以降が存在しない番号でも緑）。
                #       この書き方は規範層で 322 + 29 + 141 箇所使われている。
                #   (3) 走査範囲は face (g) で広げた（下）。
                if _max471:
                    for _m471 in _CHECKREF471.finditer(_l471):
                        for _n471 in _checknums471(_m471):
                            if _n471 > _max471:
                                _bad471.append(
                                    f"{_f471.name}:{_i471} `Check {_n471}` は実装の最大番号 {_max471} を超える")
        # (g) **走査範囲を規範層へ広げる（2026-09-22）。**
        # face (c) は `LICENSES/` しか見ておらず、**該当参照 約 3,454 件のうち 235 件
        # （6.8%）しか検証していなかった。** だが face (c) が名指しする害 ——
        # **「存在しない機械強制を根拠として示す」** —— が最も起きやすいのは
        # **規範層（check-map / runbook / CLAUDE.md / mirror）**で、そこに 1,654 + 308 + 755 件が在る。
        # ⚠ **広げる前に誤検出を測った: 3,454 件すべてが最大番号以下で、RED は 0 件。**
        # ⚠ **`docs/incident-artifacts/` と `docs/session-records/` は対象外** ——
        # 分割前に書かれた歴史記録であり、書き換えれば履歴を偽る
        # (`check-repository-consistency-map.md` §2.9 / §2.10 と同じ線引き)。
        if _max471:
            _scope471g = sorted(
                list((ROOT / "docs" / "architecture").glob("*.md"))
                + [ROOT / "CLAUDE.md", ROOT / ".claude" / "CLAUDE.md"]
                + [_q for _q in (ROOT / "docs" / "files").rglob("*.md")
                   if "incident-artifacts" not in _q.parts and "session-records" not in _q.parts])
            for _q471g in _scope471g:
                if not _q471g.exists():
                    continue
                for _i471g, _l471g in enumerate(_q471g.read_text(encoding="utf-8").splitlines(), 1):
                    for _m471g in _CHECKREF471.finditer(_l471g):
                        for _n471g in _checknums471(_m471g):
                            if _n471g > _max471:
                                _bad471.append(
                                    f"{_q471g.name}:{_i471g} `Check {_n471g}` は実装の最大番号 "
                                    f"{_max471} を超える (規範層 —— 存在しない機械強制を根拠にしている)")

        # (f) **`\u00a71.xx` の共有採番が衝突しないこと。** この採番は 4 file に分かれており
        # （comparison / review-precedents / review-corpus / reviewer-positions）、
        # **同じ番号を 2 つの file が使うと、参照は「解決する」のに別の節へ着く。**
        # **Check 471 (d)(e) は解決性しか見ないので、この形は原理的に捕捉できない。**
        # 2026-09-15 に実害: **`\u00a71.82` は既に在ったのに、見出しを `###` で grep して
        # 見落とし、「4 文書が引く節が存在しない」と誤診して新しい `\u00a71.82` を書いた。**
        # **診断が誤りで、その「修正」が本物の重複を作った。**
        # **既存の 3 件（1.67 / 1.68 / 1.69）は grandfather する** ——番号を動かすと
        # 既存の参照がどちらを指すか決められなくなる（本 file 群の規約は「節番号を動かさない」）。
        _grand471 = {"1.67", "1.68", "1.69"}
        # **⚠ 2026-09-19: 決め打ちの 5 file から導出へ変えた。** 決め打ちは書いた日の正しさしか
        # 持たず、**実測すると `dig-2026-09.md`(4) / `objection-map.md`(1) の 2 file が最初から
        # 射程外**で、同日の分割で生まれた `review-labels.md`(2) も**静かに射程外になった**
        # ——**衝突を見張る Check が、見張る対象の一部を見ていなかった**（Check 124 / 411 /
        # 435b と同じ scope-drift の族）。**共有採番が住むのは `ACD-1.0.*.md` である**ことを
        # 単一の根拠にして導出する（`REVISION-PROTOCOL.md` の §1.5 は**その文書自身の節番号**で
        # 共有系列ではないため、prefix で自然に外れる）。
        _seriesfiles471 = tuple(sorted(_p471.name for _p471 in _lic471.glob("ACD-1.0.*.md")))
        _own471 = re.compile(r"^#{1,6}\s+\**\s*(1\.\d+[a-z]{0,2})[ .\uff0e\u3000]")
        _where471 = {}
        for _sf471 in _seriesfiles471:
            _sp471 = _lic471 / _sf471
            if not _sp471.exists():
                continue
            for _sl471 in _sp471.read_text(encoding="utf-8").split("\n"):
                _ms471 = _own471.match(_sl471)
                if _ms471:
                    _where471.setdefault(_ms471.group(1), []).append(_sf471)
        for _sid471, _fs471 in sorted(_where471.items()):
            if len(_fs471) > 1 and _sid471 not in _grand471:
                _bad471.append(
                    f"\u00a7{_sid471} \u304c\u8907\u6570\u306e file \u306b\u5b58\u5728\u3059\u308b: {_fs471} "
                    f"\uff08\u53c2\u7167\u306f\u89e3\u6c7a\u3059\u308b\u304c\u5225\u306e\u7bc0\u3078\u7740\u304f\uff09")

        # (h) **他文書を行番号 (`L123`) で指さないこと。** 行番号は書いた日の位置であって、
        # 読む日の位置ではない。2026-09-24 に `ACD-1.2-CHANGELIST.md` の確定手順の表が
        # `submission-reference.md` を 11 箇所行番号で指しており、**9 箇所が既に別の行を指していた**
        # （確定の日に表どおり置換すると別の文を書き換える）。件数か導出コマンドで書く。
        # 法令の条番号 (フランス知的財産法典の L122-8 など・後ろに「-」が続く) は行番号ではない (2026-11-30・72 の観測: jurisdictions に
        #   「`rounds/…snapshot.txt`）**: L122-8 は」と書いて RED になり、語の順を変えて逃げた)。L\d+ の直後の「-」で外す
        _lnref471 = re.compile(r"`[\w./-]+\.(?:md|txt|py)`[^|\n]{0,8}\bL\d{2,4}\b(?!-)")
        for _lf471 in sorted(_lic471.glob("*.md")):
            for _li471, _ll471 in enumerate(_lf471.read_text(encoding="utf-8").split("\n"), 1):
                if _lnref471.search(_ll471):
                    _bad471.append(f"{_lf471.name}:{_li471} \u884c\u756a\u53f7\u3067\u4ed6\u6587\u66f8\u3092\u6307\u3057\u3066\u3044\u308b (face h)")

        # (j) **同じ文書の中で `## ` 見出しが重複しないこと**（2026-11-01・portfolio-bb の発見・同日 2 件）。
        #   jurisdictions.md に「## 9.」が 2 つあり（footer の後ろに節が追記された）、他文書の「§9」がどちらを
        #   指すか決まらなかった / AS-OF.md に同一の「## 2026-09-25 に足した行…」が中身ごと 2 回入っていた。
        #   (f) は §番号の衝突を見るが、番号の無い見出しや同一ファイル内の重複は射程外だった。
        #   `### ` は定型の小見出し（「この節が establish しないこと」等）が正当に繰り返されるので対象外
        #   （含めると 8 file を誤検出した・実測）。
        for _error471j in _head_regressions471j():
            _bad471.append(_error471j)
        for _hf471 in sorted(_lic471.glob("*.md")):
            for _h in _duplicate_heads471j(_hf471.read_text(encoding="utf-8")):
                _bad471.append(f"{_hf471.name}: 見出しまたは節番号「{_h[:60]}」が 2 回以上ある (§ 参照の着地点が決まらない)")

        check(
            not _bad471,
            f"Check 471: \u30c9\u30b7\u30a8\u306e\u53c2\u7167\u8a18\u6cd5 8 \u5f62 (rounds/ \u30d1\u30b9 / B<n> / Check N / \u540d\u6307\u3057\u306e \u00a7N.M / \u88f8\u306e \u00a7N.M / section B.0 / \u5171\u6709\u63a1\u756a\u306e\u4e00\u610f\u6027 / \u884c\u756a\u53f7\u53c2\u7167\u306e\u4e0d\u5728) \u304c\u3059\u3079\u3066\u89e3\u6c7a\u3057\u3001\u540c\u3058\u6587\u66f8\u306e ## \u898b\u51fa\u3057\u304c\u91cd\u8907\u3057\u306a\u3044",
            (f"Check 471: \u30c9\u30b7\u30a8\u5185\u306e\u53c2\u7167\u304c\u89e3\u6c7a\u3057\u306a\u3044: {_bad471}\u3002"
             "**`rounds/` \u306f\u300c\u4e00\u6b21\u8cc7\u6599\u306f\u3053\u3053\u306b\u5728\u308b\u300d\u3068\u3044\u3046\u8a3c\u62e0\u306e\u4e3b\u5f35\u305d\u306e\u3082\u306e**\u3067\u3042\u308a\u3001"
             "**`B<n>` \u306f\u65b9\u91dd\u3092\u6c7a\u3081\u3066\u3044\u308b register \u306e\u9805\u76ee**\u3067\u3042\u308a\u3001"
             "**`Check <N>` \u306f\u5b58\u5728\u3057\u306a\u3044\u6a5f\u68b0\u5f37\u5236\u3092\u6839\u62e0\u3068\u3057\u3066\u793a\u3059\u3053\u3068\u306b\u306a\u308b**\u3002"
             "\u53c2\u7167\u5148\u3092\u76f4\u3059\u304b\u3001\u53c2\u7167\u3092\u3084\u3081\u3066\u8a18\u8ff0\u306b\u305b\u3088"),
            blocking=True,
        )
        # 471l (ADVISORY): 行への link の範囲と、直前の引用の頭がその行に在ること (docstring の 471l)
        _cache471l, _links471l, _pairs471l = {}, 0, 0
        _bad471l = _line_span_regressions471l() + _quote_key_regressions471l()
        for _lf471l in sorted(_lic471.glob("*.md")):
            for _li471l, _ln471l in enumerate(_lf471l.read_text(encoding="utf-8").split("\n"), 1):
                for _m471l in re.finditer(r"\]\(([^)\s#]+\.(?:txt|md))#L(\d+)(?:-L(\d+))?\)", _ln471l):
                    _t471l = (_lf471l.parent / _m471l.group(1)).resolve()
                    _links471l += 1
                    if _t471l not in _cache471l:
                        _cache471l[_t471l] = _t471l.read_text(encoding="utf-8", errors="replace") if _t471l.is_file() else None
                    _L471l = _cache471l[_t471l]
                    _a471l, _b471l = int(_m471l.group(2)), int(_m471l.group(3) or _m471l.group(2))
                    _where471l = f"{_lf471l.name}:{_li471l} の {_m471l.group(1).split('/')[-1]}#L{_a471l}"
                    _count471l, _span471l = _line_span471l(_L471l, _a471l, _b471l) if _L471l is not None else (0, None)
                    if _span471l is None:
                        _bad471l.append(f"{_where471l}: 行の範囲が無い ({'file が無い' if _L471l is None else f'{_count471l} 行'})")
                        continue
                    _q471l = _last_quote471l(_ln471l, _m471l.start())
                    if _q471l and _m471l.group(1).endswith(".txt"):
                        _pairs471l += 1
                        if _quote_key471l(_q471l) not in _norm471l(" ".join(_span471l)):
                            _bad471l.append(f"{_where471l}: 直前の引用の頭「{_q471l[:30]}…」がその行 (±1) に無い")
        check(
            not _bad471l,
            f"Check 471l: 行への link {_links471l} 本の範囲が対象に在り、直前の引用との組 {_pairs471l} 本で引用がその行に在る",
            (f"Check 471l (ADVISORY): 行への link が外れている: {_bad471l[:5]}。link の行番号を写しの実際の行へ直すか、"
             "引用をその行の語に直す (写しは byte が動かないので、外れは書いた日の打ち間違い)"),
            blocking=False,
        )
        # 471m (ADVISORY): 合議の記録の議題の名指しが、その議題の行か見出しを持つ冊を指す (docstring の 471m・2026-12-03)
        import doctest as _dt471m
        import _lib_agenda_refs as _ar471m
        _n471m, _bad471m = _ar471m.agenda_ref_problems(ROOT)
        if _dt471m.testmod(_ar471m, verbose=False).failed:
            _bad471m.append("_lib_agenda_refs の doctest が失敗")
        check(
            not _bad471m,
            f"Check 471m: 冊と議題を並べた名指し {_n471m} か所が、その議題の行か見出しを持つ冊を指す",
            (f"Check 471m (ADVISORY): 名指した冊にその議題の行も見出しも無い: {_bad471m[:5]}。合議の記録の冊が分かれたら、"
             "名指しを議題の行が在る冊へ直す (門で固定した GATE.md は門の読みの後に直す)"),
            blocking=False,
        )
    else:
        # 対象が無いのに黙って skip しない (2026-11-02): 改名・移動を正しく済ませると他の Check は全部緑のまま、
        # ここだけが OK も ERROR も出さずに消える (460 / 469 で踏んだ形)。
        check(False, "Check 471: 対象ファイル",
              f"Check 471: 検査対象 {_rounds471.relative_to(ROOT).as_posix()} が無い —— 改名・移動したならこの Check の参照先を直す (黙って skip しない)")
