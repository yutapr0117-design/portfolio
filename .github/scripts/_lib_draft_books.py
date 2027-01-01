"""作業版の読みの冊 (UNIQUE-READING・CLAUSE-REFERENCE-DRAFT) が 0 冊のとき、黙らずに理由を言うか止まる (2026-12-04・本文の案・機械層)。

**なぜ在るか**: stale_draft_quotes (下・2026-12-22 に _lib_draft_counts から無改変で移した) は「.txt の無い版」の ACD-1.N-UNIQUE-READING.md と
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


def named_version_has(before: str, frag: str, texts: dict[str, str]) -> bool:
    """引用の前で最後に名乗った版 (「1.5 §2.3(b) also says:」「ACD-1.6 の」) の本文に、その引用が逐語で在るか。

    提出対象より後の凍結版 (いまなら 1.5・1.6) を名乗って正しく引いた文は、草案に無くても古い引用ではない (2026-12-25)。名乗っただけでは
    通さず、その版の本文に当てる。

    >>> T = {"1.5": "that the work was processed, or was the starting point", "1.6": "a feature is not learned"}
    >>> named_version_has("Under ACD-1.6 x. 1.5 §2.3(b) also says: ", "that the work was processed", T)
    True
    >>> [named_version_has(b, "that the work was processed", T) for b in ("1.5 says x; ACD-1.6 says: ", "the draft says: ", "§1.5 says: ")]
    [False, False, False]
    """
    names = re.findall(r"(?<![\d.§])(?:ACD-)?(1\.\d)(?!\d)", before)
    return bool(names) and frag in texts.get(names[-1], "")


def stale_draft_quotes(root: Path) -> list[tuple[str, str, str]]:
    """Check 470 の問いの引用の枝 (ADVISORY) の本体: 法律家と実務家への問い・作業中の版の逐条リファレンス・§19 (一意に定める記録) が
    引く草案の文の断片 (5 語以上) のうち、いまの草案に逐語で無く、どれかの ACD の本文と 5 語の連なりを 4 割以上共有するもの
    (= ACD の文の引用で、外の法源や発言の引用ではない)。段落のその引用の前後が旧版・試作の前・発言者と日付を名乗れば除く。
    表の行は 1 行ずつを段落として読む。返り値: [(ファイル名, 段落の頭 60 字, 断片)] —— list_open_items が段落の頭 (§19 の行の
    "- §x.y") から帯の人を決める (2026-11-20 に Check 470 から移した)。"""
    lic = root / "LICENSES"

    def n(s):
        return re.sub(r"\s+", " ", s).lower().strip(" .,;:")

    def g(s):
        w = re.findall(r"[a-z0-9']+", s.lower())
        return {" ".join(w[i:i + 5]) for i in range(len(w) - 4)}
    drs = sorted(lic.glob("ACD-1.[1-9]-DRAFT.txt"), key=lambda p: "HAS BEEN FROZEN" in p.read_text(encoding="utf-8").split("\n", 1)[0])
    d = n(drs[0].read_text(encoding="utf-8").split(RULE, 1)[-1]) if drs else ""
    # 問いは提出対象の条を引くので、提出対象の本文に逐語で在る文も古い文ではない (2026-11-24: 1.5 草案が全文を書き直した日に、
    #   1.4 を引く問いが全部「いまの草案に無い」と出た)
    from _lib_dossier import submission_target_version
    tv = submission_target_version(lic)
    tp = lic / f"ACD-{tv}.txt"
    # 「前の版」の印は提出対象より前の版 (2026-11-29・d7): 決め打ちの `1\.[0-3]` は提出対象が 1.4 のいまは正しいが、提出対象を替えた日に
    #   古くなる (472b は提出対象 1.0 の時代の `1\.[1-9]` のまま残り、1.4 へ替えた後に向きが逆になって週次 probe で SURVIVED した)
    older = "".join(str(i) for i in range(int(tv.split(".")[1]))) or "x"
    # 末尾と次の版の冒頭をつないだ引用・5語列に証拠能力を与えない。
    witnesses = (d, n(tp.read_text(encoding="utf-8")) if tp.exists() else "")
    G = set()
    for p in sorted(lic.glob("ACD-1.*.txt")):
        G.update(g(p.read_text(encoding="utf-8")))
    frozen = {p.stem[4:]: n(p.read_text(encoding="utf-8").split(RULE, 1)[-1]) for p in lic.glob("ACD-1.[0-9].txt")}
    cref = [p.name for p in sorted(lic.glob("ACD-1.[1-9]-CLAUSE-REFERENCE-DRAFT.md"))
            if not (lic / p.name.replace("-CLAUSE-REFERENCE-DRAFT.md", ".txt")).exists()]
    uniq = [p.name for p in sorted(lic.glob("ACD-1.[1-9]-UNIQUE-READING.md"))
            if not (lic / p.name.replace("-UNIQUE-READING.md", ".txt")).exists()]
    out = []
    # 質問集は分冊しうる (QUESTIONS-FOR-COUNSEL-*.md・2026-11-30): 名で 1 冊だけを読むと、分けた冊の古い草案の引用が黙って外れる
    qfc = [p.name for p in sorted(lic.glob("QUESTIONS-FOR-COUNSEL*.md"))]
    for f in qfc + ["QUESTIONS-FOR-PRACTITIONERS.md"] + cref + uniq:
        qt = (lic / f).read_text(encoding="utf-8") if (lic / f).exists() else ""
        paras = [x for b in re.split(r"\n\s*\n", qt) for x in (b.split("\n") if b.lstrip().startswith(("|", "- §")) else [b])]
        for para in paras:
            fl = " ".join(para.split())
            # §19 の行で、試作が本文に入った行 (「試作 Tnn で入った」) の「別の読み」の欄は、試作の前の文を引くのが本旨なので除く
            #   (2026-11-20: 行を 1 つずつ段落として読むようにしたら、閉じた試作の行の別の読みが古い文として出た)
            alt_end = fl.find(" | ", fl.find("別の読み")) if fl.startswith("- §") and re.search(r"試作 T\d+ で入った", fl) else -1
            for m in re.finditer(r'\*"([^"]{12,})"\*', fl):
                if 0 <= m.start() < alt_end:
                    continue
                if re.search(r"(?<![\d.§])(?:ACD-)?1\.[" + older + r"](?![\d])|earlier version|T\d+ ?(?:の前|より前)|before T\d+|as adopted on"
                             r"|氏 \d{4}-\d{2}", fl[:m.start()] + fl[m.end():m.end() + 40]):
                    continue
                # §19 の行の「根拠:」の後の引用は、定義から作業中の草案の文 (2026-12-09・ドシエの依頼): 試作で入って後の採用で消えた語は
                #   凍結した版のどれにも無いので、「ACD の文の引用か」の 4 割の照らしで外れ、議題 104 の採用で語が消えた 3 行 (§10.2 T228・
                #   §6.1 T235・§1.12 T282) が素通りした。根拠の引用は 4 割の照らしを外して照らす。「改まった」の注の行 (歴史の行) は除く
                basis = f in uniq and fl.startswith("- §") and 0 <= fl.find("根拠") < m.start() and "改まった" not in fl
                for fr in re.split(r"\s*(?:…|\.\.\.)\s*", m.group(1)):
                    nf, gs = n(fr), g(fr)
                    if len(fr.split()) >= 5 and not any(nf in w for w in witnesses) and not named_version_has(fl[:m.start()], nf, frozen) and gs and (basis or len(gs & G) >= 0.4 * len(gs)):
                        out.append((f, fl[:60], fr))
    return out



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
        # 提出版の先頭にだけ後半がある。単独の版にないため根拠の引用に使えない。
        lic = lic / "LICENSES"
        lic.mkdir()
        (lic / "ACD-1.9-DRAFT.txt").write_text("the grant under this", encoding="utf-8")
        (lic / "ACD-1.0.txt").write_text("dedication survives", encoding="utf-8")
        (lic / "ACD-1.9-UNIQUE-READING.md").write_text(
            '- §2.5 | 根拠 *"the grant under this dedication survives"* |', encoding="utf-8")
        if len(stale_draft_quotes(lic.parent)) != 1:
            errors.append("2 版をまたぐ引用を見落とした")
    import doctest
    r = doctest.testmod(__import__("_lib_draft_books"))
    if r.failed or not r.attempted:
        errors.append(f"doctest: {r.failed} 件失敗 / {r.attempted} 件")
    return errors
