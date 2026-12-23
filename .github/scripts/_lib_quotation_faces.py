"""_lib_quotation_faces.py — checks_license_quotation の 470d と 506 の本体 (2026-11-30・d7 が移した)。

checks_license_quotation.py が 549 行で行の advisory (500・Check 52) を越えたので、470d (clause-numbers の宣言と面への載り・逆側の ADVISORY) と
506 (判例を引く段落の根拠の在りか) の本体を、本文を変えずにここへ移した。docstring の項目と `# ── N.` の見出しと呼び出しは
checks_license_quotation.py に残る (Check 45 の三点の一致)。面の一覧 (_OUTWARD470B・_FACES506) は呼ぶ側が渡す。
470c (外向きの文書が前の版にだけ在る文を版を名乗らずに引かないこと) の本体も 2026-12-22 に同じ受け方でここへ移した
(checks_license_quotation.py が 500/500 だった・機械層。名から頭の _ を外し、面の一覧を引数にしただけ)。
"""
import re

def declared_faces_470d(ROOT, check, _OUTWARD470B):
    """470d の本体 (docstring の 470d)。返り値なし。"""
    L = ROOT / "LICENSES"
    faces = {p.name for g in _OUTWARD470B for p in L.glob(g)}
    declared = []
    for p in sorted(L.glob("*.md")):
        t = p.read_text(encoding="utf-8")
        # 区切りは独立した行だけ。description やコメント中の --- で後ろの宣言を落とさない。
        header = re.match(r"\A---[ \t]*\n(.*?)\n---[ \t]*(?:\n|\Z)", t, re.S)
        fm = header.group(1) if header else ""
        if re.search(r"^clause-numbers:", fm, re.M):
            declared.append(p.name)
    miss = [n for n in declared if n not in faces]
    check(bool(declared) and not miss,
          f"Check 470d: 冒頭で clause-numbers を宣言する外向きの文書 {len(declared)} 冊が、すべて引用の照合の面 (_OUTWARD470B) に在る",
          (f"Check 470d: clause-numbers を宣言するのに引用の照合の面 (_OUTWARD470B) に無い文書: {miss}。審査者に条の番号で読ませる文書なので、"
           "checks_license_quotation._OUTWARD470B に足す (470b・470c・506 と paraphrase_sheet がそこから面を導く)"
           if declared else "Check 470d: clause-numbers を宣言する文書が 1 つも読めない (front matter の形が変わったなら直す —— 無いと黙らせない)"),
          blocking=True)
    # 470d の逆側 (ADVISORY・議題 42 の 72 の条件・470d の名で出す —— ADVISORY は mutation で捕捉を測れないので枝番を分けない): 宣言も面への載りも無いまま §N.M を 10 以上引く冊を数えて出す。作業記録は名の型で外し、
    #   型に当たらない記録は _NOT_OUTWARD470D に理由つきで外す。残りは「外向きなら宣言して面へ・記録なら理由を書いて外す」の候補
    part1 = part1_max_470d(L)
    cands = []
    for p in sorted(L.glob("*.md")):
        if p.name in faces or p.name in declared or p.name in _NOT_OUTWARD470D or _RECORD470D.search(p.name):
            continue
        n = section_refs_470d(p.read_text(encoding="utf-8"), part1)
        if n >= 10:
            cands.append(f"{p.name} ({n})")
    check(not cands,
          "Check 470d (ADVISORY・逆側): §N.M を 10 以上引くのに宣言も面への載りも無い冊は 0 (作業記録は名の型と理由の表で外した)",
          (f"Check 470d (ADVISORY・逆側): §N.M を 10 以上引くのに clause-numbers の宣言も _OUTWARD470B への載りも無い冊: {cands}。"
           "審査者に条の番号で読ませる文書なら冒頭に clause-numbers を書いて面へ、作業記録なら _NOT_OUTWARD470D に理由を書いて外す"),
          blocking=False)
    # 470d (ADVISORY・宣言の無い面) (2026-12-23・議題 148・機械層の発議): 逆側の ADVISORY は 470b の面を外し、508 は宣言の在る冊しか見ないので、
    #   面に在るのに clause-numbers を宣言しない冊は、議題 146 の付け替えの A の冊 (ADOPTING ほか) でもどこにも拾われなかった。名に版を
    #   持つ冊 (ACD-1.N.*・ACD-1.N-*) は名がその版の番号を名乗るので外す (Check 470 の版の地図)。理由の表 _UNDECLARED_FACE_REASONS470D
    #   の初期値はドシエが冊ごとに決める。表が来るまでは候補を全部名指す (黙らせない)。BLOCKING にするかは替えた日の後の別の議題
    undecl = []
    for p in sorted(L.glob("*.md")):
        if (p.name not in faces or p.name in declared or p.name in _UNDECLARED_FACE_REASONS470D
                or re.match(r"ACD-\d+\.\d+[.-]", p.name)):
            continue
        n = section_refs_470d(p.read_text(encoding="utf-8"), part1)
        if n >= UNDECLARED_FACE_LINE470D:
            undecl.append(f"{p.name} ({n})")
    check(not undecl,
          f"Check 470d (ADVISORY・宣言の無い面): 面に在り §N.M を {UNDECLARED_FACE_LINE470D} 以上引く冊 (名に版を持たない) は、すべて clause-numbers を宣言するか理由の表に在る",
          (f"Check 470d (ADVISORY・宣言の無い面): 面に在り §N.M を {UNDECLARED_FACE_LINE470D} 以上引くのに clause-numbers の宣言も理由も無い冊 {len(undecl)}: {undecl}。"
           "条の番号の読み方を冒頭で宣言する (clause-numbers: ACD-x.y・記録なら clause-numbers-role: record も) か、"
           "_lib_quotation_faces._UNDECLARED_FACE_REASONS470D に理由を書いて外す"),
          blocking=False)


def part1_max_470d(L) -> int | None:
    """どの版の本文 (ACD-1.N.txt・草案も) にも在る §1 の条の番号の最大 (1.0 / 1.4 は 1.10・1.6 草案は 1.13)。本文が 1 つも読めなければ None
    (数えから何も外さない —— 名指す側へ倒す)。"""
    nums = [int(x) for t in L.glob("ACD-1.*.txt") for x in re.findall(r"(?m)^\s*1\.(\d{1,2})\s", t.read_text(encoding="utf-8"))]
    return max(nums) if nums else None


def section_refs_470d(text: str, part1: int | None = None) -> int:
    r"""470d の 2 つの ADVISORY が数える条の参照 §N.M の数。§1.NNN (採掘の記録の節の番号・§1.565 の形) は条でないので数えない
    (2026-12-23・議題 148 の (a)・採掘の条件: 旧い型 (?![\d.]\d) は §1.565 の頭の §1.56 を条と数えていた)。§N.M.K (節の中の小節) も数えない。
    採掘の節は 2 桁 (§1.46) でも引かれるので、part1 (どの版の §1 の最大・part1_max_470d) を渡せば §1.M で M がそれより大きいものも外す
    (2026-12-23・採掘の注: 線を 1 にしたので、§1.46 だけを引く冊が名指されないように)。

    >>> section_refs_470d("§2.1 と § 7.2(b)、§10.4 は条")
    3
    >>> section_refs_470d("§1.565 は採掘の節、§2.1.3 は小節、§1.7 は条")
    1
    >>> section_refs_470d("§1.46 は採掘の節、§1.13 は条", part1=13), section_refs_470d("§1.46 と §1.13", part1=None)
    (1, 2)
    """
    refs = re.findall(r"§\s?(\d{1,2})\.(\d{1,2})(?!\d|\.\d)", text)
    return sum(1 for a, b in refs if part1 is None or a != "1" or int(b) <= part1)


def row_versions_470c(row: str, bodies: dict) -> set:
    """errata の表の行が名乗る版の集合 (「1.0 to 1.3」は間を埋め、「all versions」は全部)。"""
    out = set()
    if re.search(r"all versions|every version|どの版も|全版", row):
        out |= set(bodies)
    # 条の番号 (「§1.6」「Section 1.3」「1.3(a)」) を版と読まない (2026-11-30・d7: 初版は §1.6・§1.7 を版 1.6・1.7 と数え、行に
    #   「§1.3」が在るだけで 1.3 を名乗ったことにしていた —— 例外が広すぎる形)
    for a, b in re.findall(r"(?<![\d.§])(?<!Section )(?<!Sections )(?<!§ )1\.(\d)(?:\s*(?:to|–|-|〜|から)\s*1\.(\d))?(?![\d(])", row):
        out |= {f"1.{k}" for k in range(int(a), int(b or a) + 1)}
    if re.search(r"from 1\.(\d) on", row):
        k0 = int(re.search(r"from 1\.(\d) on", row).group(1))
        out |= {v for v in bodies if int(v.split(".")[1]) >= k0}
    return out


def target_version_470c(ROOT, check, _OUTWARD470B):
    """470c の本体 (docstring の 470c)。返り値なし。"""
    from _lib_dossier import is_errata, submission_target_version
    L = ROOT / "LICENSES"
    tv = submission_target_version(L)
    norm = lambda s: " ".join(s.replace("\u2019", "'").split())
    bodies = {}
    for f in sorted(L.glob("ACD-1.[0-9].txt")):
        v = f.stem.split("-")[1]
        if tuple(map(int, v.split("."))) <= tuple(map(int, tv.split("."))):
            bodies[v] = norm(f.read_text(encoding="utf-8").split("-" * 80, 1)[-1])
    key = re.compile(r"\b(?:Dedicator|Dedication|the Work|Sections? \d)")
    mark = re.compile(r"(?:ACD-)?1\.[0-" + str(int(tv.split(".")[1]) - 1) + r"]\b|T\d+ の前|earlier version|formerly|used to|\bwas\b"
                      r"|no longer|corrected|replaced|旧|訂正|外し|外れ|だった|の前の形")
    faces = sorted({p for g in (*_OUTWARD470B, "ACD-OSI-BOTTLENECKS.md", "ADOPTING.md") for p in L.glob(g)})
    n, bad = 0, []
    # 段落の中で行をまたぐ引用も拾う (2026-11-27・d7・470b と同じ穴): 1 行ずつ見た版は 219 件、またいで拾うと 250 件。
    #   片の先頭 1 字の大小は区別しない —— 文頭の "So far as …" を文の途中で "so far as …" と引くのは引用の慣行で、
    #   区別すると QUESTIONS-FOR-COUNSEL の §6.2 が「1.1〜1.3 にだけ在る」と誤って出た (1.1〜1.3 は別の文の途中に小文字で在る)
    def _in(x, body):
        return x in body or (x[:1].swapcase() + x[1:]) in body
    for f in faces:
        text = f.read_text(encoding="utf-8")
        for m in re.finditer(r'\*"((?:(?!\n[ \t]*\n)[^"*]){12,}?)"\*', text):
            ln_no = text.count("\n", 0, m.start()) + 1
            q = norm(m.group(1))
            parts = [x.strip(" .,;:") for x in re.split(r"\.\.\.|…", q) if len(x.strip(" .,;:")) > 8]
            if not key.search(q) or not parts:
                continue
            n += 1
            if all(_in(x, bodies.get(tv, "")) for x in parts):
                continue
            older = [v for v in bodies if v != tv and all(_in(x, bodies[v]) for x in parts)]
            # 印を探す窓は、同じ段落の中の前 250 字・後 150 字 (旧版は「同じ行」で、折り返しの位置という偶然に依っていた。
            #   行で切ると QUESTIONS-FOR-COUNSEL §8 の *"whose infringement depends upon the use of the Work"* が、2 行前の
            #   "(in ACD-1.3)" を見ずに偽の RED になった)。段落 (空行) はまたがない
            win = text[max(0, m.start() - 250):m.end() + 150]
            a0 = m.start() - max(0, m.start() - 250)
            pa = max(win.rfind("\n\n", 0, a0), -1) + 1
            pb = win.find("\n\n", a0 + len(m.group(0)))
            if older and not mark.search(win[pa:pb if pb >= 0 else len(win)]):
                # errata の表の行 (議題 43 の例外 (2)・2026-11-30): 行は前の版の欠陥を述べるのが本旨で、版の名は行の 2 列目
                #   (「§5.2 (1.0 to 1.3)」) や見出し (frozen 1.1 / 1.2 / 1.3) に在り、引用のすぐ近くに無い。行が名乗る版のどれかの本文に
                #   逐語で在れば名乗りとして数える (名乗る版に無ければ RED のまま —— 印を広げすぎない)
                row = text[text.rfind("\n", 0, m.start()) + 1:text.find("\n", m.end())]
                if is_errata(f.name) and re.match(r"\|\s*\*{0,2}E\d+", row) and set(older) & row_versions_470c(row, bodies):
                    continue
                bad.append(f"{f.name}:{ln_no} ({'/'.join(older)}) *\"{q[:70]}\"*")
    check(bool(faces) and bool(bodies.get(tv)) and not bad,
          f"Check 470c: 外向きの文書の ACD の引用 {n} 件が、提出対象 ACD-{tv} の本文に在るか、前の版を名乗るか経緯の印を持つ",
          (f"Check 470c: 前の版にだけ在る文を、版を名乗らずに引いている {len(bad)} 件: {bad[:5]}。直し方は 2 つのどちらか: "
           f"(1) 引用を ACD-{tv} の本文の文に直す、(2) その引用のすぐ近く (同じ行) に版の名を 1 句添える —— 例 "
           "\"(in ACD-1.0)\"・\"ACD-1.3 said\"・「1.3 まで」。経緯の文なら「旧」「was」「no longer」などの印でもよい" if faces and bodies.get(tv) else
           f"Check 470c: 外向きの文書か ACD-{tv} の本文を読めない (黙って skip しない)"),
          blocking=True)


def declaration_boundary_selftest_errors():
    """実際の 470d を一時資料に当て、メタデータ内の区切り文字で面が消えないことを見る。"""
    from pathlib import Path
    import tempfile
    base = "---\nclause-numbers: ACD-1.4\n---\n"
    cases = (
        ("宣言した未掲載の面", base, False),
        ("引用符内の区切り", '---\ndescription: "Text --- qualification"\nclause-numbers: ACD-1.4\n---\n', False),
        ("コメント中の区切り", "---\n# text --- detail\nclause-numbers: ACD-1.4\n---\n", False),
        ("複数行の値の区切り", "---\ndescription: |\n  Text --- detail\nclause-numbers: ACD-1.4\n---\n", False),
        ("区切り行の空白", base.replace("---\n", "--- \t\n"), False),
        ("CRLF", base.replace("\n", "\r\n"), False),
        ("本文中の宣言", "---\ntitle: Example\n---\nclause-numbers: ACD-1.4\n", True),
        ("宣言の無いヘッダ", "---\ntitle: Example\n---\n", True),
        ("区切りでない長い横線", "----\nclause-numbers: ACD-1.4\n----\n", True),
        ("ヘッダ無し", "No metadata here.\n", True),
    )
    bad = []
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        licenses = root / "LICENSES"
        licenses.mkdir()
        (licenses / "known.md").write_text(base, encoding="utf-8")
        for label, text, wanted in cases:
            (licenses / "unlisted.md").write_text(text, encoding="utf-8")
            observed = []

            def record(ok, good, error, blocking=True):
                if blocking:
                    observed.append((bool(ok), error))

            declared_faces_470d(root, record, ["known.md"])
            if (len(observed) != 1 or observed[0][0] != wanted
                    or (not wanted and "unlisted.md" not in observed[0][1])):
                bad.append(f"470d front matter: {label}")
    # 宣言の無い面の ADVISORY (議題 148・2026-12-23): 面に在り宣言の無い冊を名指し、宣言・版の名・理由の表・§1.NNN だけの冊は名指さない。
    #   ADVISORY は週次 probe で捕捉を測りにくいので、ここ (489 の BLOCKING) で形を当てる
    import doctest
    runner = doctest.DocTestRunner(verbose=False)
    for test in doctest.DocTestFinder().find(section_refs_470d, "section_refs_470d", globs={"section_refs_470d": section_refs_470d}):
        runner.run(test, out=lambda _x: None)
    if runner.failures:
        bad.append("470d の §N.M の数え (section_refs_470d) の doctest が外れた")
    refs = "§2.1 と §7.2(b) " * 5  # 線 (UNDECLARED_FACE_LINE470D) の上
    for label, name, text, wanted in (("宣言の無い面", "face.md", refs, True),
                                       ("宣言した面", "face.md", "---\nclause-numbers: ACD-1.4\n---\n" + refs, False),
                                       ("版を名に持つ面", "ACD-9.4.face.md", refs, False),
                                       ("理由の表の冊", "reasoned-face.md", refs, False),
                                       ("採掘の節だけの面", "face.md", "§1.565 " * 10, False),
                                       ("1 件の面", "face.md", "§2.1 だけ", True),
                                       ("0 件の面", "face.md", "条を引かない", False)):
        with tempfile.TemporaryDirectory() as directory:
            licenses = Path(directory) / "LICENSES"
            licenses.mkdir()
            (licenses / "declared.md").write_text(base, encoding="utf-8")
            (licenses / name).write_text(text, encoding="utf-8")
            seen = []
            _UNDECLARED_FACE_REASONS470D["reasoned-face.md"] = "自己検査の作り物"
            try:
                declared_faces_470d(Path(directory), lambda ok, good, error, blocking=True: seen.append((ok, error))
                                    if "宣言の無い面" in good else None, ["declared.md", name])
            finally:
                del _UNDECLARED_FACE_REASONS470D["reasoned-face.md"]
            if len(seen) != 1 or (not seen[0][0]) != wanted or (wanted and name not in seen[0][1]):
                bad.append(f"470d 宣言の無い面: {label}")
    return bad


# 470d の逆側が外す作業記録の名の型 (採掘・審査の記録・起草の記録・register と errata・運用の記録)。導入の日に 72 の基準 (§N.M が 10 以上・宣言なし・
#   面に無し) に当たった 66 冊のうち 59 冊がこの型だった
_RECORD470D = re.compile(r"readings|review-(?!responses)|reviewer-|board-decisions|dig-|gap-|census|corpus|outcomes|precedents|labels|venue|rules|doctrine"
                         r"|TRIAL|CHANGELIST|SELF-AUDIT|EFFECT-DIFF|UNIQUE-READING|TRIAGE|DRAFT|against|errata|BOTTLENECKS"
                         r"|READ-THREADS|AUDIT|OSI-EVENTS|PEER-REVIEW|BLIND|REFLECTION|AS-OF|FROZEN|README|PLAN|PROTOCOL|SYNTHESIS|LEGAL")
# 型に当たらない記録 (理由つき・470d の逆側)。jurisdictions と comparison は 1.0 と 1.4 の番号が混ざる冊で、面に入れるかは議題 43 で数えて決める
# 面に在るのに clause-numbers を宣言しない冊の理由 (470d の ADVISORY・宣言の無い面・議題 148)。冊の名 → 理由。初期値はドシエが冊ごとに決め、
#   議題 146 の付け替えの A の冊 (〔補い〕込み) を「記録」に入れない (入れると ADVISORY がその冊について黙る)
# 線 (2026-12-23・議題 148 の条件 (b)・ドシエの判断): 1。A の SUBMISSION-MATERIALS-DECIDERS は 6 か所とも「ACD-1.4 の §」なのに 10 では
#   名指されなかった。1 にして増える冊は ACD-OSI-BOTTLENECKS-POSTING (1 か所) だけで、それは理由の表に入れる
UNDECLARED_FACE_LINE470D = 1
# 初期値はドシエが 3 群に振り分けた (2026-12-23・道具 acd-compact/34-agenda148-reasons-1223.py): 群 1 (名に版を持つ記録) は名の型で
#   外れるので表に入れない (ACD-1.6-CLAUSE-REFERENCE-DRAFT も ACD-1.6- で外れる)。群 2 (版をまたぐ記録) だけを入れる。群 3 (議題 146 の A・
#   9 冊) は入れない —— 宣言するまで作業の一覧に出る。表に入る A の冊は 0 (ドシエが A の 20 冊と照らした)
_BOTTLENECKS_REASON470D = "1.0〜1.6 草案の条を行ごとに版を名乗って引く記録。出す版の番号へ付け替えない (議題 146 の B)"
_UNDECLARED_FACE_REASONS470D = {name: _BOTTLENECKS_REASON470D for name in (
    "ACD-OSI-BOTTLENECKS.md", "ACD-OSI-BOTTLENECKS-B3.md", "ACD-OSI-BOTTLENECKS-B6.md", "ACD-OSI-BOTTLENECKS-B8.md",
    "ACD-OSI-BOTTLENECKS-B10.md", "ACD-OSI-BOTTLENECKS-B15.md", "ACD-OSI-BOTTLENECKS-EXTERNAL.md", "ACD-OSI-BOTTLENECKS-POSTING.md")}
_NOT_OUTWARD470D = {
    "ACD-1.0.discussion-log.md": "license-discuss から license-review への橋渡しの議論ログ (記録)",
    "ACD-1.4-RESEARCH-RECORDS.md": "1.4 の作業で外部資料を当てた記録 (audience は実装者と監査人)",
    "ACD-1.0.jurisdictions-sources.md": "jurisdictions の §9 に届いた法源とその原典の写し (原典の逐語を持つので 470b の本文照合の対象でない)",
    "ACD-1.0.jurisdictions-sources-2.md": "同じ法源の 2 冊目 (§9d 以降・2026-12-05 に行の予算で分けた・1 冊目と同じ理由で 470b の本文照合の対象でない)",
    "ACD-1.5-EXAMPLES-MATERIAL.md": "1.5 草案と 1.4 を比べる架空の例の材料 (本文役の作業場・入口から引かない・議題 61・2026-12-03)",
    "ACD-1.6-CODEX-ISSUES.md": "Codex の issue 33 本の題と本文の逐語の写し (議題 135・2026-12-21)。§N.M は Codex が 1.6 草案の条番号で書いた問いのままで、今の本文として読ませる面でない",
    "REASONS-1.0-TO-1.4.md": "1.0 → 1.4 の変更と理由の 1 枚 (議題 62)。1.0〜1.3 の語と各版の変更の一覧を歴史として引き、条番号は版ごとに違うので、今の本文として引く 470b の面に入れない",
}


_NAME506 = r"[A-Z][A-Za-z'&.-]+(?: (?:[A-Z][A-Za-z'&.-]+|of|de|Pty|Ltd|Inc\.?|LLC|plc|AG|GmbH)){0,4}"
_CASE506 = re.compile(
    # 語の頭から拾い、除くのは引用符の中のスレッド名 ("Static v. Dynamic Linking -- redux") だけ。初版は `*` の後ろも除いたので、
    #   斜体の判例名 (*McCallum v Projector Films*) を語の途中 ("Callum v …") から拾っていた (2026-11-29・d7)
    rf"(?<![\"\u201c])\b{_NAME506} v\.? {_NAME506}(?=[^。\n|]{{0,40}}?(?:\b(?:19|20)\d\d\b|Cir\.|FCA|EWHC|EWCA|UKSC|UKHL|BGH|"
    r"F\.\s?(?:2d|3d|4th|Supp)|U\.S\.|S\.\s?Ct\.|判決|裁判所|Court))"
    r"|\[(?:19|20)\d\d\]\s+(?:FCA|FCAFC|HCA|EWHC|EWCA|UKSC|UKHL|NSWSC|SCC|ONCA|FC)\s+\d+"
    r"|\bBGH\b[^。|\n]{0,30}?\b[IVX]+\s?ZR\s?\d+/\d+|\b\d+\s+U\.S\.\s+\d+|\b\d+\s+F\.\s?(?:2d|3d|4th)\s+\d+"
    r"|(?:最高裁|最判|最決|知財高裁|知財高判|高裁|高判|地裁|地判|大審院)[^。\n|]{0,24}?(?:令和|平成|昭和|大正)\s?(?:元|\d+)\s?年"
    r"|[（(](?:ネ|ワ|受|オ|行コ|行ウ|行ケ|ラ|許)[)）]\s?第\s?\d+\s?号"
    # 仏・EU・独の番号の形 (2026-11-29・72 の依頼): 閉じた PR 4433 が「破毀院 2006 年 11 月 21 日（n° 05-19.294）」を在りかも未読の印も
    #   無く引いていて、506 は拾えなかった。main では Ryanair v PR Aviation（C-30/14）と「I ZR 69/08」(BGH の前置き無し) も漏れていた
    r"|破毀院[^。\n|]{0,30}?(?:19|20)\d\d\s?年|\bCour de cassation\b|\bCass\.\s?(?:civ|com|soc|crim|ass|ch)\w*"
    r"|\bn°\s?\d{2}-\d{2}\.\d{3}\b|\bC-\d{1,3}/\d{2}\b|\b[IVX]+\s?ZR\s?\d+/\d{2}\b")
# CELEX は EUR-Lex の文書を一意に名指す番号で、URL と同じく辿れる (2026-11-29: Ryanair の主文の段は CELEX で在りかを名指す)
_SRC506 = re.compile(r"rounds/[\w./-]+|https?://\S+|\bCELEX:\s?\d{5}[A-Z]{1,2}\d{4}")
_DEPTH506 = re.compile(r"全文|full text|judgment text|解説|commentary|要旨|secondary|headnote|catchwords")
_UNREAD506 = re.compile(r"当たっていない|未読|読めていない|(?i:\bnot (?:read|checked|consulted)\b)")
_STATUTE506 = re.compile(r"(?:Civil Code|Civ\. Code|Copyright Act(?: \d{4})?|Copyright, Designs and Patents Act|UrhG|BGB|CPI|著作権法|民法)"
                         r"\s*(?:§|s\.|ss\.|section|第|art\.|Art\.)?\s*\d+")


def has_source_506(paragraph):
    """Require a nonempty HTTP(S) host, or keep the local/CELEX alternatives.

    This checks a location's structure only, not DNS, reachability, provenance,
    correspondence to a case, or the truth of a legal conclusion.
    """
    from urllib.parse import urlsplit

    # A whole URL token is consumed once: an invalid URL containing rounds/
    # must not provide a second, apparently local, source from inside itself.
    for match in _SRC506.finditer(paragraph):
        value = match.group(0)
        if not value.startswith(("http://", "https://")):
            return True
        value = value.rstrip(".,;!?*" + chr(96) + "'\"<>")
        # Strip surrounding prose/Markdown closers, preserving balanced path
        # parentheses and IPv6 brackets in the URI itself.
        pairs = {")": "(", "]": "[", "}": "{", "）": "（", "」": "「", "』": "『", "】": "【"}
        while value and value[-1] in pairs and value.count(value[-1]) > value.count(pairs[value[-1]]):
            value = value[:-1].rstrip(".,;!?*" + chr(96) + "'\"<>")
        try:
            parsed = urlsplit(value)
            if parsed.scheme in ("http", "https") and parsed.hostname:
                parsed.port  # A malformed port is not a usable HTTP authority.
                return True
        except ValueError:
            continue
    return False


def paragraphs_506(text):
    """空行と ATX 見出しで区切る。見出しは下位の見出しと直後の本文まで結び、同格・上位で止める。"""
    blocks, start, off, fence = [], None, 0, None

    def flush(end):
        nonlocal start
        if start is not None:
            blocks.append((start, text[start:end], 0))
            start = None

    for line in text.splitlines(keepends=True):
        in_fence = fence is not None
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})([^\r\n]*)", line)
        if marker:
            token, tail = marker.groups()
            if fence and token[0] == fence[0] and len(token) >= fence[1] and not tail.strip():
                fence = None
            elif not fence and (token[0] != "`" or "`" not in tail):
                fence = (token[0], len(token))
        heading = not in_fence and re.match(r"^ {0,3}(#{1,6})(?:[ \t]+|[\r\n]*$)", line)
        if heading:
            flush(off)
            blocks.append((off, line, len(heading[1])))
        elif not line.strip():
            flush(off)
        elif start is None:
            start = off
        off += len(line)
    flush(len(text))
    paras = []
    for off, piece, level in blocks:
        if paras and paras[-1][2] and (not level or level > paras[-1][2]):
            first = paras[-1][0]
            paras[-1] = (first, text[first:off + len(piece)], level)
        else:
            paras.append((off, piece, level))
    return [(off, piece) for off, piece, _ in paras]


def existing_local_sources_506(root, paragraph):
    """Mask missing local sources without changing remote tokens or locations.

    A local path must name a file inside LICENSES/rounds. This does not read
    its contents or establish that it supports the case cited in the paragraph.
    """
    directory = (root / "LICENSES" / "rounds").resolve()  # 呼び出しごとに 1 度 (2026-12-23・機械層: 一致ごとに解いていた)

    def keep(match):
        value = match.group(0)
        if not value.startswith("rounds/"):
            return value
        # A full HTTP(S) token is consumed by _SRC506 before any rounds/ path
        # inside it. Sentence punctuation is not part of a snapshot filename.
        local = value.rstrip(".")
        try:
            path = (root / "LICENSES" / local).resolve(strict=True)
            if path.is_relative_to(directory) and path.is_file():
                return value
        except (OSError, ValueError, RuntimeError):
            pass
        return " " * len(value)

    return _SRC506.sub(keep, paragraph)


DRAFT_REFERENCE_FACE = "ACD-1.*-CLAUSE-REFERENCE-DRAFT.md"


def empty_face_patterns(L, patterns) -> list[str]:
    """型ごとに 1 冊は当たるかを見て、当たらない型を返す (470b・506 の「改名・移動で型が空」の止め)。

    作業中の版の逐条の下書き (DRAFT_REFERENCE_FACE) だけは、版を確定して下書きを凍結版の名 (ACD-N.M.clause-reference.md) へ
    改名した日から、次版の逐条を作る日まで 0 冊になる (2026-12-04 の 1.5 の確定・1.4 も 11-23〜24 の 1 日)。その間は空を許す ——
    ただし作業中の版の名で逐条らしい別の形の文書 (clause / reference / 逐条) が在れば、改名の取りこぼしとして空を許さない。

    >>> import tempfile, pathlib
    >>> d = pathlib.Path(tempfile.mkdtemp())
    >>> _ = (d / "ACD-1.5.txt").write_text("x"); _ = (d / "ACD-1.6-DRAFT.txt").write_text("x")
    >>> empty_face_patterns(d, (DRAFT_REFERENCE_FACE, "FAQ*.md"))
    ['FAQ*.md']
    >>> _ = (d / "ACD-1.6-clause-ref.md").write_text("x")
    >>> empty_face_patterns(d, (DRAFT_REFERENCE_FACE,))
    ['ACD-1.*-CLAUSE-REFERENCE-DRAFT.md']
    >>> (d / "ACD-1.6-clause-ref.md").unlink(); (d / "ACD-1.6-DRAFT.txt").unlink()
    >>> empty_face_patterns(d, (DRAFT_REFERENCE_FACE,))
    ['ACD-1.*-CLAUSE-REFERENCE-DRAFT.md']
    """
    out = []
    for g in patterns:
        if any(L.glob(g)):
            continue
        if g == DRAFT_REFERENCE_FACE:
            working = [m.group(1) for p in L.glob("ACD-1.*-DRAFT.txt")
                       if (m := re.fullmatch(r"ACD-(1\.\d+)-DRAFT\.txt", p.name)) and not (L / f"ACD-{m.group(1)}.txt").exists()]
            stray = [p.name for v in working for p in L.glob(f"ACD-{v}*")
                     if re.search(r"(?i)clause|reference|逐条", p.name)]
            if working and not stray:
                continue
        out.append(g)
    return out


def case_sources_506(ROOT, _FACES506):
    """506 の本体。返り値: [(緑か, OK の文, ERROR の文, BLOCKING か), …] —— check の呼び出しは checks_license_quotation の 506 の区間に残す
    (Check 105 は区間の中に自分の番号を名指す check 呼び出しを求める)。文の頭の「Check 506」は呼ぶ側が付ける。"""
    """506 の本体 (docstring の 506)。返り値なし。"""
    L = ROOT / "LICENSES"
    files = sorted({p for g in _FACES506 for p in L.glob(g)})
    empty = empty_face_patterns(L, _FACES506)
    n = unread = statute_nosrc = shallow = 0
    bad = []
    for f in files:
        text = f.read_text(encoding="utf-8")
        # 見出しだけの判例は、連続する下位見出しと直後の本文の出典で検査する。同格・上位へは渡さない。
        # 空行が無くても ATX 見出しで区切り、別節の URL / 未読の印を根拠として借りない。
        for off, para in paragraphs_506(text):
            if para.strip():
                sources = existing_local_sources_506(ROOT, para)
                ms = list(_CASE506.finditer(para))
                if ms:
                    n += len(ms)
                    if not re.search(r"rounds/", para) and re.search(r"https?://", para) and not _DEPTH506.search(para):
                        shallow += 1
                    if not has_source_506(sources):
                        if _UNREAD506.search(para):
                            unread += 1
                        else:
                            bad.append(f"{f.name}:{text.count(chr(10), 0, off + ms[0].start()) + 1} 「{ms[0].group(0)[:50]}」")
                elif _STATUTE506.search(para) and not has_source_506(sources):
                    statute_nosrc += 1
    bad += [f"型 {g!r} に当たる文書が無い (改名・移動したなら _FACES506 を直す)" for g in empty]
    return [(bool(files) and n >= 8 and not bad,
             f": 審査者が読む面 {len(files)} 冊の判例の引用 {n} 件の段落が、rounds/ の写しか URL か「未読」の明示を持つ",
             (f": 判例を引く段落に根拠の在りか (rounds/ の path・URL・「当たっていない / 未読 / not read」) が無い {len(bad)} 件: "
              f"{bad[:6]}。記憶で書いた判例は捏造と区別がつかない —— 写しを rounds/ に置くか (add_law_snapshot.py)、一次資料の URL と取得日を"
              "同じ段落に書く。確かめていないなら、そう書く" if files and n >= 8 else
              f": 判例の引用が {n} 件しか拾えない (8 件以上のはず。形か対象の glob が外れた)"),
             True),
            (True,
             f" (ADVISORY): 根拠の在りかの代わりに「未読」の明示で通った判例の段落 {unread} 件・URL だけで読んだ深さ (全文 / 解説 等) の語が無い"
             f"判例の段落 {shallow} 件・条文を引くのに写しも URL も無い段落 {statute_nosrc} 件"
             "（増えたら、逃げ道として使われていないか・条文の写しを置くべきかを読む）",
             "", False)]



def source_url_self_test():
    """Run the real case-source consumer with old/new location predicates."""
    import json
    from pathlib import Path
    import sys
    from tempfile import TemporaryDirectory
    from unittest.mock import patch

    cases = (
        ("https host", "https://example.invalid/judgment", True, True),
        ("http host", "http://example.invalid/judgment", True, True),
        ("query and fragment", "https://example.invalid/?case=1#paragraph-2", True, True),
        ("explicit port", "https://example.invalid:443/judgment", True, True),
        ("empty default port", "https://example.invalid:/judgment", True, True),
        ("IPv6 host", "https://[2001:db8::1]/judgment", True, True),
        ("bare IPv6 host", "https://[2001:db8::1]", True, True),
        ("Markdown link port", "[source](https://example.invalid:443)", True, True),
        ("balanced path", "[source](https://example.invalid/case_(2024))", True, True),
        ("quoted URL", '"https://example.invalid:443"', True, True),
        ("angle URL", "<https://example.invalid/judgment>", True, True),
        ("local snapshot", "rounds/synthetic.txt", True, True),
        ("CELEX", "CELEX: 62013CJ0030", True, True),
        ("missing host path", "https:///judgment", True, False),
        ("missing HTTP host", "http:///judgment", True, False),
        ("missing host query", "https://?case=123", True, False),
        ("missing host fragment", "https://#case", True, False),
        ("port without host", "https://:443/judgment", True, False),
        ("userinfo without host", "https://user@/judgment", True, False),
        ("empty IPv6 host", "https://[]/judgment", True, False),
        ("invalid IPv6 host", "https://[not-ipv6]/judgment", True, False),
        ("nonnumeric port", "https://example.invalid:abc/judgment", True, False),
        ("out-of-range port", "https://example.invalid:70000/judgment", True, False),
        ("URL containing local-looking path", "https:///rounds/synthetic.txt", True, False),
        ("URL containing CELEX-looking query", "https://?CELEX:62013CJ0030", True, False),
        ("later real host", "https:///missing https://example.invalid/judgment", True, True),
        ("separate local source", "https:///missing rounds/synthetic.txt", True, True),
        ("separate CELEX", "https:///missing CELEX: 62013CJ0030", True, True),
        ("explicit unread", "https:///missing not read", True, True),
        ("source absent", "source omitted", False, False),
    )
    prefix = "\n\n".join(
        f"[2020] FCA {n} — synthetic fixture. https://example.invalid/{n} full text"
        for n in range(1, 9)) + "\n\n"
    module = sys.modules[__name__]
    revised = has_source_506
    legacy = lambda paragraph: bool(_SRC506.search(paragraph))
    failures, evidence = [], []
    with TemporaryDirectory(prefix="acd-case-source-uri-") as temporary:
        root = Path(temporary)
        (root / "LICENSES").mkdir()
        # 手元の写しは実在して初めて出典に数える (#6112)。対照が名指す写しを置く (2026-12-03)
        (root / "LICENSES" / "rounds").mkdir()
        (root / "LICENSES" / "rounds" / "synthetic.txt").write_text("Synthetic snapshot.\n", encoding="utf-8")
        face = root / "LICENSES/fixture.md"
        for name, location, old_expected, new_expected in cases:
            face.write_text(prefix + "Alpha v. Beta (2024): " + location + "\n", encoding="utf-8")
            for mode, predicate, expected in (
                    ("legacy", legacy, old_expected), ("revised", revised, new_expected)):
                with patch.object(module, "has_source_506", predicate):
                    result = case_sources_506(root, ("fixture.md",))[0]
                if bool(result[0]) != expected or "引用 9 件" not in result[1]:
                    failures.append(f"{name}/{mode}: {result!r}, expected {expected}")
                if not expected and "fixture.md:17 " not in result[2]:
                    failures.append(f"{name}/{mode}: missing source location")
                evidence.append({"case": name, "mode": mode, "valid": bool(result[0])})

    # The shipped documents are read only. Verify the entire result, including
    # advisory counters, so current ordinary URL notation remains compatible.
    from checks_license_quotation import _FACES506
    repository = Path(__file__).resolve().parents[2]
    with patch.object(module, "has_source_506", legacy):
        old_result = case_sources_506(repository, _FACES506)
    new_result = case_sources_506(repository, _FACES506)
    if old_result != new_result or not all(item[0] for item in new_result if item[3]):
        failures.append("current dossier results changed or are not valid")
    if failures:
        print("\n".join(failures))
        return 1
    print(json.dumps(evidence, ensure_ascii=False, sort_keys=True))
    print(f"source-URI self-test: {len(evidence) + 1} passed")
    return 0


def self_test():
    """実際の506を一時文書に当てる。合成した事件名は法的資料として扱わない。"""
    from pathlib import Path
    from tempfile import TemporaryDirectory

    case = "Alpha v. Beta (2024)"
    source = "https://example.test/alpha full text"
    prefix = "\n\n".join(f"[2020] FCA {n} — synthetic fixture. https://example.test/{n} full text"
                           for n in range(1, 9)) + "\n\n"
    fixtures = [
        ("same paragraph", f"{case}: {source}\n", True),
        ("own heading source", f"## {case}: {source}\n", True),
        ("heading then own paragraph", f"## {case}\n\n{source}\n", True),
        ("heading without blank", f"## {case}\n{source}\n", True),
        ("own unread marker", f"## {case}\n\nnot read\n", True),
        ("initial-capital unread marker", f"{case}: Not read.\n", True),
        ("uppercase unread marker", f"{case}: NOT CHECKED.\n", True),
        ("not consulted marker", f"{case}: not consulted.\n", True),
        ("readiness is not unread", f"{case}: not ready for submission.\n", False),
        ("readability is not unread", f"{case}: not readable in this font.\n", False),
        ("own snapshot path", f"## {case}\n\nrounds/synthetic.txt\n", True),
        ("missing source", f"{case}: source is omitted.\n", False),
        ("unrelated paragraph", f"{case}: source is omitted.\n\n{source}\n", False),
        ("sibling heading URL", f"## {case}\n\n## Other topic {source}\n", False),
        ("parent heading URL", f"### {case}\n\n## Other topic {source}\n", False),
        ("source in child heading", f"## {case}\n\n### Source {source}\n", True),
        ("child heading then own paragraph", f"## {case}\n\n### Source\n\n{source}\n", True),
        ("sibling heading unread", f"## {case}\n\n## Other topic not read\n", False),
        ("new heading without blanks", f"## {case}\n## Other topic\n{source}\n", False),
        ("prose before new heading", f"{case}\n## Other topic\n{source}\n", False),
        ("new heading unread", f"{case}\n## Other topic\nnot read\n", False),
        ("empty ATX heading", f"{case}\n##\n{source}\n", False),
        ("indented ATX heading", f"{case}\n   ## Other topic\n{source}\n", False),
        ("literal hash", f"{case}\n#not-a-heading\n{source}\n", True),
        ("escaped heading", f"{case}\n\\## literal\n{source}\n", True),
        ("seven hashes", f"{case}\n####### literal\n{source}\n", True),
        ("backtick fence", f"```text\n{case}\n## literal\n{source}\n```\n", True),
        ("tilde fence", f"~~~\n{case}\n## literal\n{source}\n~~~\n", True),
        ("long fence and short literal", f"````\n{case}\n```\n## literal\n{source}\n````\n", True),
        ("heading after closed fence", f"```\n{case}\n```\n## Other topic\n{source}\n", False),
    ]
    failed = []
    with TemporaryDirectory(prefix="acd-case-source-") as directory:
        root = Path(directory)
        (root / "LICENSES").mkdir()
        # 手元の写しは LICENSES/rounds/ に実在して初めて出典に数える (#6112)。対照が名指す写しを置く (2026-12-03)
        (root / "LICENSES" / "rounds").mkdir()
        (root / "LICENSES" / "rounds" / "synthetic.txt").write_text("Synthetic snapshot.\n", encoding="utf-8")
        face = root / "LICENSES" / "face.md"
        for name, tail, expected in fixtures:
            text = prefix + tail
            face.write_text(text, encoding="utf-8")
            result = case_sources_506(root, ("face.md",))[0]
            ok = result[0] == expected
            if expected:
                ok = ok and "引用 9 件" in result[1]
            else:
                line = text.count("\n", 0, text.index(case)) + 1
                ok = ok and f"face.md:{line} " in result[2]
            ok = ok and all(text[off:off + len(para)] == para for off, para in paragraphs_506(text))
            if not ok:
                failed.append(name)
    return len(fixtures), failed


if __name__ == "__main__":
    import sys
    if "-h" in sys.argv or "--help" in sys.argv:
        print(__doc__)
    elif sys.argv[1:] == ["--self-test-source-urls"]:
        # 2 本の PR がそれぞれ __main__ を足していた（2026-12-02 の結合で 1 つへ・Check 456 は後ろの def を NameError と見る）
        raise SystemExit(source_url_self_test())
    elif sys.argv[1:] == ["--self-test-empty-faces"]:
        import doctest
        _t = doctest.DocTestFinder().find(empty_face_patterns)[0]
        _res = doctest.DocTestRunner(verbose=False).run(_t)
        print(f"empty-faces doctest: {_res.attempted - _res.failed} / {_res.attempted} passed")
        raise SystemExit(1 if _res.failed or not _res.attempted else 0)
    elif sys.argv[1:] == ["--self-test"]:
        count, failed = self_test()
        for name in failed:
            print(f"FAIL: {name}")
        print(f"self-test: {count - len(failed)} / {count} case-source boundary checks passed")
        raise SystemExit(1 if failed else 0)
    else:
        print(__doc__)
