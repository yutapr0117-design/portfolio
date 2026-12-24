"""
checks_license_entry.py — 審査者が最初に開く入口の面 (入口・送る材料・添付の欄) が、原文と提出対象に合うかを見る Check 群
(extracted from checks_license_references.py — check.py split track・category "entry faces")。

**なぜ切り出したか (2026-11-26・df)**: checks_license_references.py が advisory (600) を越えた (678 行)。残る側は「参照は解決する」
の 1 つの invariant (471・492〜496) を持ち、ここは Check 472 の下位部 (472l〜472p・472r) —— 入口の面の引用・語数・送る本文の版・
添付の欄 —— だけを持つ。472 の本体は checks_license_submission.py に在り、900 行に近いので下位部をこちらへ置いていた。
本文は無改変で移した (行の中身は byte で同じ・字下げも同じ)。

Self-integrity: aggregated by _aggregate_check_numbers() via CHECK_SOURCE_FILES (472 の下位部だけなので、番号の inventory は
checks_license_submission.py の 472 の項が持つ)
"""
import re
import subprocess


def message_version_claims(submission):
    """送る材料の版名と、出来事として限定されていない別の版を返す。"""
    text = re.sub(r"<!--\s*SUPERSEDED-LETTER:[^>]*-->.*?<!--\s*/SUPERSEDED-LETTER\s*-->", " ", submission, flags=re.S)
    target_match = re.search(r"<!--\s*SUBMISSION-TARGET:\s*(ACD-\d+\.\d+)\s*-->", text)
    target = target_match.group(1) if target_match else None
    # 2026-11-23 (議題3b): §B.0 は送る手紙から、オーナーが自分の言葉で書くための事実と表になった。
    # 別の版の名は出来事の文脈を持つ文だけに在ってよい。file 名 (ACD-1.0.gap-measurements.md など) は版の主張に数えない。
    start = text.find("### B.0 Facts for the owner's message")
    end = text.find("### B.1 ", start + 1) if start >= 0 else -1
    material = text[start:end] if 0 <= start < end else ""
    # sent を present/represents/unsent、record を unrecorded の一部として拾うと、
    # 現在形で別の版を提出すると述べても、過去の出来事として照合から外れてしまう。
    historical = re.compile(r"\b(?:post(?:ed|ings?)|sent|drafted|record(?:ed|s|ing)?|history|was rejected)\b|→", re.I)
    ids, bad = [], set()
    for match in re.finditer(r"(?<![\w-])(ACD-\d+\.\d+)(?!\.[A-Za-z])", material):
        version = match.group(1)
        ids.append(version)
        sentence = material[max(material.rfind(". ", 0, match.start()), material.rfind("\n", 0, match.start()), 0):
                            min(x for x in (material.find(". ", match.end()), material.find("\n", match.end()), len(material)) if x >= 0)]
        if target and version != target and not historical.search(sentence):
            bad.add(version)
    return target, ids, sorted(bad)


def message_version_selftest_errors():
    """現在の主張に似た部分語を、実際の 472o の読取へ渡して履歴の免除と区別する。"""
    head = ("<!-- SUBMISSION-TARGET: ACD-1.4 -->\n### B.0 Facts for the owner's message\n"
            "ACD-1.4 is the target. ACD-1.4 is attached. ACD-1.4 is under review.\n")
    cases = (
        ("The submission presents ACD-1.4 for approval.", False),
        ("The submission presents ACD-1.0 for approval.", True),
        ("ACD-1.0 represents the submitted text.", True),
        ("The unrecorded target is ACD-1.0.", True),
        ("The unsent target is ACD-1.0.", True),
        ("ACD-1.0 is the text for approval.", True),
        ("ACD-1.0 was sent to the list in August.", False),
        ("ACD-1.0 WAS POSTED on 2026-08-26.", False),
        ("ACD-1.0 appears here as a record.", False),
        ("ACD-1.0 was recorded on 2026-08-26.", False),
        ("The earlier postings concerned ACD-1.0.", False),
        ("ACD-1.0 → ACD-1.4 is the historical comparison.", False),
    )
    problems = []
    for sentence, wanted in cases:
        target, ids, bad = message_version_claims(head + sentence + "\n### B.1 Reference material\n")
        if target != "ACD-1.4" or ids.count(target) < 3 or bool(bad) != wanted:
            problems.append(f"472o version context: {sentence}")
    return problems


def licence_reading_cost(reviewers, read_text):
    """表がリンクする本文を、凍結時と同じ「題名から」の範囲で数える。

    >>> row = '| [text](ACD-1.4.txt) | **3** | the licence: current |'
    >>> licence_reading_cost(row, lambda name: 'A short text')
    (3, [])
    >>> licence_reading_cost(row.replace('**3**', '**1**'), lambda name: 'A short text')[1]
    ['ACD-1.4.txt: 表は 1 語 / 実測 3 語']
    >>> licence_reading_cost(row + '\\n' + row, lambda name: 'A short text')[0] is None
    True
    >>> licence_reading_cost(row, lambda name: '')[0] is None
    True
    >>> licence_reading_cost(row, lambda name: 'header ignored\\n' + '-' * 80 + '\\nA short text')
    (3, [])
    """
    rows = re.findall(r"\((ACD-\d+\.\d+\.txt)\) \| \*\*([\d,]+)\*\* \| the licence\b", reviewers)
    if len(rows) != 1:
        return None, ["the licence の行が 1 つに定まらない"]
    filename, stated = rows[0]
    try:
        from prepare_version_freeze import size
        words, _ = size(read_text(filename))
    except (OSError, UnicodeError) as exc:
        return None, [f"{filename}: 本文を読めない ({exc})"]
    if not words:
        return None, [f"{filename}: 本文が空"]
    claimed = int(stated.replace(",", ""))
    return words, [] if claimed == words else [f"{filename}: 表は {claimed} 語 / 実測 {words} 語"]


def _planned_version_event_472o(after_version):
    """Recognize only listed affirmative prospective/conditional passive forms.

    The phrase must immediately follow this version (allowing inline Markdown).
    This is a bounded guard, not a tense parser for arbitrary English.
    """
    text = re.sub(r"[\x60*_]", "", after_version).lstrip()
    return bool(re.match(
        r"(?:(?:will|would|shall)\s+(?:be|have\s+been)|"
        r"(?:am|is|are)\s+(?:going\s+to|to)\s+be)"
        r"\s+(?:(?:formally|publicly|officially)\s+)?(?:sent|posted|drafted|recorded)\b",
        text, re.I))


def message_version_claims(submission):
    """送る材料の版名と、出来事として限定されていない別の版を返す。"""
    text = re.sub(r"<!--\s*SUPERSEDED-LETTER:[^>]*-->.*?<!--\s*/SUPERSEDED-LETTER\s*-->", " ", submission, flags=re.S)
    target_match = re.search(r"<!--\s*SUBMISSION-TARGET:\s*(ACD-\d+\.\d+)\s*-->", text)
    target = target_match.group(1) if target_match else None
    # 2026-11-23 (議題3b): §B.0 は送る手紙から、オーナーが自分の言葉で書くための事実と表になった。
    # 別の版の名は出来事の文脈を持つ文だけに在ってよい。file 名 (ACD-1.0.gap-measurements.md など) は版の主張に数えない。
    start = text.find("### B.0 Facts for the owner's message")
    end = text.find("### B.1 ", start + 1) if start >= 0 else -1
    material = text[start:end] if 0 <= start < end else ""
    # sent を present/represents/unsent、record を unrecorded の一部として拾うと、
    # 現在形で別の版を提出すると述べても、過去の出来事として照合から外れてしまう。
    historical = re.compile(r"\b(?:post(?:ed|ings?)|sent|drafted|record(?:ed|s|ing)?|history|was rejected)\b|→", re.I)
    ids, bad = [], set()
    for match in re.finditer(r"(?<![\w-])(ACD-\d+\.\d+)(?!\.[A-Za-z])", material):
        version = match.group(1)
        ids.append(version)
        sentence_end = min(x for x in (material.find(". ", match.end()), material.find("\n", match.end()), len(material)) if x >= 0)
        sentence = material[max(material.rfind(". ", 0, match.start()), material.rfind("\n", 0, match.start()), 0):sentence_end]
        # A whole word such as sent can still describe a plan, not a past event.
        # Bind the listed prospective form to this version, so another version's
        # future clause does not invalidate an actual earlier posting.
        planned = _planned_version_event_472o(material[match.end():sentence_end])
        if target and version != target and (planned or not historical.search(sentence)):
            bad.add(version)
    return target, ids, sorted(bad)


def message_version_selftest_errors():
    """現在の主張に似た部分語を、実際の 472o の読取へ渡して履歴の免除と区別する。"""
    head = ("<!-- SUBMISSION-TARGET: ACD-1.4 -->\n### B.0 Facts for the owner's message\n"
            "ACD-1.4 is the target. ACD-1.4 is attached. ACD-1.4 is under review.\n")
    cases = (
        ("The submission presents ACD-1.4 for approval.", False),
        ("The submission presents ACD-1.0 for approval.", True),
        ("ACD-1.0 represents the submitted text.", True),
        ("The unrecorded target is ACD-1.0.", True),
        ("The unsent target is ACD-1.0.", True),
        ("ACD-1.0 is the text for approval.", True),
        ("ACD-1.0 was sent to the list in August.", False),
        ("ACD-1.0 WAS POSTED on 2026-08-26.", False),
        ("ACD-1.0 appears here as a record.", False),
        ("ACD-1.0 was recorded on 2026-08-26.", False),
        ("The earlier postings concerned ACD-1.0.", False),
        ("ACD-1.0 → ACD-1.4 is the historical comparison.", False),
    )
    problems = []
    for sentence, wanted in cases:
        target, ids, bad = message_version_claims(head + sentence + "\n### B.1 Reference material\n")
        if target != "ACD-1.4" or ids.count(target) < 3 or bool(bad) != wanted:
            problems.append(f"472o version context: {sentence}")
    return problems


def run(ctx):
    """Run the entry-face sub-checks of 472. ctx carries shared check()/ROOT by reference."""
    ROOT = ctx.ROOT
    check = ctx.check
    # 472l — OSI の FAQ として引く文が rounds/ の本文に在ること (2026-11-06)。Check 472 の下位部だが、
    #   checks_license_submission.py が 900 行に近いのでここに置く。REVIEWERS は FAQ の行の引用を全部、
    #   材料表は "FAQ" の直後の引用だけを見る (同じ長い行に別の出典の引用が並ぶので、行の単位では誤検出する)。
    def _n472l(_t):
        return " ".join(_t.replace("’", "'").replace("“", '"').replace("”", '"').split()).lower()

    _snap472l = sorted((ROOT / "LICENSES" / "rounds").glob("*-osi-faq-*-snapshot.txt"))
    _src472l = _n472l(_snap472l[-1].read_text(encoding="utf-8")) if _snap472l else ""
    _quotes472l = []
    for _f472l in sorted((ROOT / "LICENSES").glob("REVIEWERS*.md")):  # 入口と、入口から移した記録の頁 (2026-11-24・議題 14)
        for _l472l in _f472l.read_text(encoding="utf-8").splitlines():
            if _l472l.startswith("|") and "FAQ" in _l472l:
                from verify_dossier_quotations import italic_quotes as _iq472l  # 内側の引用符を含む引用も拾う
                _quotes472l += [(_f472l.name, _q) for _q in _iq472l(_l472l, 10)]
    for _sm472l in sorted((ROOT / "LICENSES").glob("SUBMISSION-MATERIALS*.md")):  # 材料表と分冊 (2026-12-23: §1c の FAQ の段を -CASE へ移した)
        _quotes472l += [(_sm472l.name, _q) for _q in re.findall(r'(?<!OSAID の )FAQ[^*"]{0,60}\*"([^"]{10,})"\*', _sm472l.read_text(encoding="utf-8"))]
    _miss472l = [f"{_f}: {_q[:60]}" for _f, _q in _quotes472l if _n472l(_q).rstrip(".,") not in _src472l]
    # 床は異なる引用の数で数える (2026-12-23・統合の依頼・(A)): 出現の数は同じ文を 2 度書くと増え、重複を消すと減るので被覆の物差しに
    #   ならない (REVIEWERS-RECORD と材料表が同じ 2 文を引き、材料表の中でも 1 文が 2 度 —— 出現 9・異なる 6)。床の由来は導入
    #   (ade84176e) の 3 → e6534db25 の 8 (出現)。異なる引用で 6 (いまの値): 異なる 1 文が消えると RED、重複の整理では鳴らない
    _uniq472l = {_n472l(_q).rstrip(".,") for _f, _q in _quotes472l}
    check(
        len(_uniq472l) >= 6 and not _miss472l,
        f"Check 472l: OSI の FAQ として引く異なる {len(_uniq472l)} 文 (出現 {len(_quotes472l)}) が rounds/ の本文に在る",
        (f"Check 472l: OSI の FAQ として引く文が保存した本文と違う: {_miss472l or f'異なる引用が {len(_uniq472l)} 文で床の 6 を割った (引用の印 *\"…\"* を外したか、引用か本文が見つからない)'}。"
         "承認されるべき理由の先頭に置いた出典なので、語を動かさない。REVIEWERS.md の表は「FAQ」の語を含む行の"
         "引用をすべて FAQ の写しに当てるので、FAQ 以外の出典の引用を足すなら行を分けよ"),
        blocking=True,
    )

    # 472m — 入口の短い経路の表の語数が実物と合うこと (2026-11-07・portfolio-00 の依頼)。審査者に示す読む費用で、
    #   objection-map を直すたびに手で書き直していた (同じ日に 2,451 → 2,608)。合計は「≈」なので 10 語の幅を持つ。
    _rv472m = (ROOT / "LICENSES" / "REVIEWERS.md").read_text(encoding="utf-8")
    _map472m = re.search(r"\(ACD-1\.0\.objection-map\.md\) \| \*\*([\d,]+)\*\* \|", _rv472m)
    _lic472m = re.search(r"\(ACD-\d+\.\d+\.txt\) \| \*\*([\d,]+)\*\* \| the licence\b", _rv472m)
    _two472m = re.search(r"\| ~(\d+) \|", _rv472m)
    _sum472m = re.search(r"\*\*≈ ([\d,]+) words\*\*", _rv472m)
    _real472m = len((ROOT / "LICENSES" / "ACD-1.0.objection-map.md").read_text(encoding="utf-8").split())
    _lw472m, _bad472m = licence_reading_cost(_rv472m, lambda name: (ROOT / "LICENSES" / name).read_text(encoding="utf-8"))
    import doctest
    import sys
    if doctest.testmod(sys.modules[__name__]).failed:
        _bad472m.append("読む費用の本文照合の自己対照に失敗")
    if not (_map472m and _lic472m and _two472m and _sum472m):
        _bad472m.append("表の行か合計が読めない")
    else:
        _got472m = [int(_m.group(1).replace(",", "")) for _m in (_lic472m, _two472m, _map472m, _sum472m)]
        if _got472m[2] != _real472m:
            _bad472m.append(f"objection-map {_got472m[2]} 語 / 実測 {_real472m} 語")
        if abs(sum(_got472m[:3]) - _got472m[3]) > 10:
            _bad472m.append(f"合計 ≈ {_got472m[3]} 語 / 3 行の和 {sum(_got472m[:3])} 語")
    # ドシエ全体の語数は増え続けるので 10% の幅を持つ。09-28 の値のまま 3 分の 1 少なく述べていた (2026-11-07)。
    #   閾値は三段で、違うのは意図どおり (2026-11-24・cd の問い): sync_stated_counts.py --apply が差 5% を越えたら先に書き換え、
    #   472m は 8% で ADVISORY、10% で BLOCKING —— sync を回し忘れた PR だけを止める。5% と 10% の間で緑のまま書き換わるのは正常
    _all472m = re.search(r"is \*\*([\d,]+) words\*\*, \*\*(\d+) times the licence\*\*", _rv472m)
    _ls472m = subprocess.run(["git", "ls-files", "-z", "LICENSES", ":!LICENSES/rounds"], cwd=ROOT, text=True, capture_output=True).stdout
    _size472m = sum(len((ROOT / _f).read_text(encoding="utf-8", errors="replace").split()) for _f in _ls472m.split("\0") if _f)
    _dev472m = None
    if not _all472m or _lw472m is None:
        _bad472m.append("ドシエ全体の語数の文が読めない")
    else:
        _said472m = int(_all472m.group(1).replace(",", ""))
        _dev472m = abs(_said472m - _size472m) / _size472m
        if abs(_said472m - _size472m) > _size472m * 0.1:
            _bad472m.append(f"ドシエ全体 {_said472m} 語 / 実測 {_size472m} 語")
        if abs(int(_all472m.group(2)) - _said472m / _lw472m) > 1:
            _bad472m.append(f"{_all472m.group(2)} 倍 / {_said472m} ÷ {_lw472m}")
    check(
        not _bad472m,
        f"Check 472m: 入口の短い経路の表がリンクする本文の {_lw472m} 語・objection-map の {_real472m} 語と合計に合い、ドシエ全体の語数も 10% の幅に収まる",
        (f"Check 472m: 入口の短い経路の表が実物と違う: {_bad472m}。審査者に示す読む費用なので、"
         "objection-map を直したら同じ commit で表と合計を直せ"),
        blocking=True,
    )
    # 幅の手前で先に鳴らす (2026-11-12・portfolio-aa の提案): 3 人の増分で語数は 1 日に数 % 動き、10% を越えた PR が
    #   他人の増分の分まで直す羽目になる (2973 で起きた)。8% を越えたら、まだ緑のうちに REVIEWERS の数を測り直す合図を出す
    if _dev472m is not None:
        check(_dev472m <= 0.08,
              f"Check 472m (ADVISORY): ドシエ全体の語数の記載と実測の差 {_dev472m:.1%} (8% の手前)",
              f"Check 472m (ADVISORY): ドシエ全体の語数の記載 {_said472m:,} 語と実測 {_size472m:,} 語の差が {_dev472m:.1%} で、"
              "BLOCKING の 10% に近い。次の増分で越える前に REVIEWERS.md の数 (と倍率) を測り直す",
              blocking=False)

    # 472n — 入口の面の斜体の引用が、rounds/ か manifest で解決すること (2026-11-07)。引用を読みやすく動かす誤りが
    #   6 回出て、どれも手の照合でしか見つからなかった。全 corpus は CI に無いので、手元で確かめた引用の hash を置く。
    #   語を 1 つ動かすと hash が外れて RED になる。直し方は --record-entry で原文に当て直すこと。
    import verify_dossier_quotations as _vdq472n
    _entry472n = _vdq472n.entry_quotes(str(ROOT))
    _keys472n, _own472n = _vdq472n.read_entry_manifest(str(ROOT))
    _base472n = _vdq472n.load_sources(str(ROOT), cache=False)
    _miss472n = [f"{_loc}: {_q[:70]}" for _q, _loc in _entry472n.items()
                 if _vdq472n.entry_key(_q) not in _keys472n and _vdq472n.norm(_q) not in _own472n
                 and not _vdq472n.present(_q, _base472n)]
    check(
        len(_entry472n) >= 100 and not _miss472n,
        f"Check 472n: 入口の面の斜体の引用 {len(_entry472n)} 件が rounds/ か確認済みの hash で解決する",
        (f"Check 472n: 入口の面の引用が原文で確かめられていない: {_miss472n or '引用を読めない'}。"
         "`DOSSIER_ARCHIVE_CACHE=<cache> python3 .github/scripts/verify_dossier_quotations.py --record-entry` で原文に当てよ。"
         "我々自身の文なら entry_quotes_verified.txt に own: の行を足す"),
        blocking=True,
    )

    # 472r — 入口の面の引用のうち、モデルを通した片にしか当たらないもの (2026-12-24・ADVISORY・採掘の問いとドシエの指摘から)。
    #   472n は、引用の字が rounds/ のどこかに在れば解決と数え、写しの取り方を区別しない。取得の道具がモデルを通して返した片
    #   (写しの頭の Form の行が *through a model* を持つ) だけが裏付けの引用は、byte で照らした引用と同じ重さではない。
    #   字が違うとは言わない。増えたら知らせ、取り直して手元抽出か byte の写しを置く道を促す (制限をかける頁では取れないことがある)
    from _lib_snapshot_forms import MODEL_ONLY_CEILING as _ceil472r, model_only_quotes as _only472r
    _n472r, _rows472r = _only472r(str(ROOT))
    check(
        _n472r >= 100 and len(_rows472r) <= _ceil472r,
        f"Check 472r (ADVISORY): 入口の面の引用 {_n472r} 件のうち、モデルを通した片にしか当たらないものは {len(_rows472r)} 件 (上限 {_ceil472r})",
        (f"Check 472r (ADVISORY): 入口の面の引用のうち、モデルを通した片 (写しの頭の Form が *through a model*) にしか当たらないものが "
         f"{len(_rows472r)} 件で、上限 {_ceil472r} を越えた: {[f'{_l}: {_q[:40]}' for _l, _q, _s in _rows472r][:6]}。"
         "一覧は `python3 .github/scripts/_lib_snapshot_forms.py`。元の頁を取り直して、手元抽出 (PDF の text 層・モデルなし) か byte の写しを"
         "rounds/ に足す。取れない出所 (制限・閉じた頁) なら、取れなかった日と理由を記録して上限を上げる (黙って上げない)"),
        blocking=False,
    )

    # 472o — 送る本文が述べる ACD の版が、提出対象であること (2026-11-07)。472f は欄の 16 箇所しか見ず、切り替えた日に
    #   "I affirm that ACD-1.0 complies" のように本文が別の版の適合を宣言したまま送られるところだった。
    _sub472o = (ROOT / "LICENSES" / "ACD-1.0.submission.md").read_text(encoding="utf-8")
    # §B.0 はオーナーが自分の言葉で書くための材料。履歴の語は単語全体で照合する。
    _tg472o, _ids472o, _bad472o = message_version_claims(_sub472o)
    check(
        sum(1 for _i in _ids472o if _tg472o and _i == _tg472o) >= 3 and not _bad472o,
        f"Check 472o: 送る本文が述べる ACD の版 {len(_ids472o)} 箇所が提出対象に合う",
        (f"Check 472o: 送る本文が提出対象でない版を述べている: {_bad472o or '本文か提出対象を読めない'}。"
         "別の版の適合を宣言したまま送らないよう、1 文ずつ読んで提出対象へ向ける"),
        blocking=True,
    )

    # 472p — 添付する本文の欄 (submission.md §A の "Canonical text") の行数・語数・SHA-256 が、欄に書いた再現のコマンドを当てた
    #   出力と一致し、出力が空でないこと (2026-11-23・議題 4・5/0/0・fc)。添付は提出対象の凍結本文の区切り線 (- × 80) より下。
    #   d7 の注意: 題の行に当たらない sed は 0 行を出し、shasum は空の値 (e3b0c442…) を返すので、「一致」だけを見ると空の値で緑に
    #   なる。行数と語数 (length_sites の「題名から」と同じ数え方) も照らし、空なら RED にする
    import hashlib as _h472p
    import doctest as _dt472p
    import _lib_review_commands as _commands472p
    _sub472p = (ROOT / "LICENSES" / "ACD-1.0.submission.md").read_text(encoding="utf-8")
    from submission_gate import canonical_attachment_row, attachment_selftest_errors
    _tg472p = re.search(r"<!--\s*SUBMISSION-TARGET:\s*(ACD-\d+\.\d+)\s*-->", _sub472p)
    _row472p, _bad472p = canonical_attachment_row(_sub472p, _tg472p.group(1) if _tg472p else "(提出対象不明)")
    _bad472p.extend(f"添付の自己対照: {_case}" for _case in attachment_selftest_errors())
    if _dt472p.testmod(_commands472p, verbose=False).failed:
        _bad472p.append("検証コマンドの完了状態の自己検査が失敗")
    _vals472p = re.search(r"\(([\d,]+) lines, ([\d,]+) words, SHA-256 `([0-9a-f]{64})`\)", _row472p)
    # 再現のコマンドは shasum -a 256 (mac) と sha256sum (Linux) のどちらの形も読む。欄に両方を併記すれば両方を照らす
    #   (2026-11-24・d7 の候補・6d の依頼: Linux の審査者は sha256sum を使うことが多い)
    _cmds472p = list(re.finditer(r"`sed '1,/\^-\\\{80\\\}\$/d' LICENSES/(ACD-\d+\.\d+)\.txt \\\| (shasum -a 256|sha256sum)`", _row472p))
    _cmd472p = _cmds472p[0] if _cmds472p else None
    if not (_row472p and _vals472p and _cmd472p and _tg472p):
        _bad472p.append("Canonical text の欄に (N lines, N words, SHA-256 `…`) か再現のコマンド (sed '1,/^-\\{80\\}$/d' LICENSES/ACD-x.y.txt \\| shasum -a 256) が無い")
    else:
        _src472p = ROOT / "LICENSES" / f"{_cmd472p.group(1)}.txt"
        for _c472p in _cmds472p:
            if _c472p.group(1) != _tg472p.group(1):
                _bad472p.append(f"コマンドの本文 {_c472p.group(1)} が提出対象 {_tg472p.group(1)} でない")
        _txt472p = _src472p.read_text(encoding="utf-8") if _src472p.exists() else ""
        _ls472p = _txt472p.split("\n")
        _cut472p = next((_i for _i, _l in enumerate(_ls472p) if _l == "-" * 80), None)
        _att472p = "\n".join(_ls472p[_cut472p + 1:]) if _cut472p is not None else ""
        _n_lines472p, _n_words472p = _att472p.count("\n"), len(_att472p.split())
        _sha472p = _h472p.sha256(_att472p.encode("utf-8")).hexdigest()
        # 欄のコマンドそのものも shell で実行して照らす (2026-11-24・d7 の条件「GNU と BSD の sed で同じ値」): 上の Python の切り出しは
        #   sed の振る舞いを真似ているだけなので、欄の sed が GNU sed (CI は Linux) で同じ値を出すかは測っていなかった。mac の BSD sed
        #   では d7 と 5e が ce76f3ab… を実測済み。shasum が無い環境 (一部の Linux) では sha256sum で同じ出力を作る
        import shutil as _sh472p
        for _c472p in _cmds472p:
            # この環境に無い方の道具は、在る方で同じ出力を作る (shasum -a 256 と sha256sum は同じ 1 行を出す)
            _tool472p = _c472p.group(2)
            if not _sh472p.which(_tool472p.split()[0]):
                _tool472p = "sha256sum" if _sh472p.which("sha256sum") else "shasum -a 256"
            _cmd_shell472p = _c472p.group(0).strip("`").replace("\\|", "|").replace(_c472p.group(2), _tool472p)
            _run472p = subprocess.run(_cmd_shell472p, shell=True, cwd=ROOT, capture_output=True, text=True)
            _problem472p = _commands472p.sha256_result_problem(
                _run472p.returncode, _run472p.stdout, _run472p.stderr, _sha472p)
            if _problem472p:
                _bad472p.append(f"欄のコマンド ({_c472p.group(2)}) の実行: {_problem472p}")
        if not _n_lines472p or not _n_words472p:
            _bad472p.append(f"再現のコマンドの出力が空 ({_src472p.name} に区切り線が無いか、その下が空)")
        _want472p = (int(_vals472p.group(1).replace(",", "")), int(_vals472p.group(2).replace(",", "")), _vals472p.group(3))
        if _want472p != (_n_lines472p, _n_words472p, _sha472p):
            _bad472p.append(f"欄 {_want472p[0]} 行・{_want472p[1]} 語・{_want472p[2][:12]}… / 出力 {_n_lines472p} 行・{_n_words472p} 語・{_sha472p[:12]}…")
    check(not _bad472p,
          f"Check 472p: 添付の本文の欄の行数・語数・SHA-256 が、再現のコマンドの出力と一致 (空でない)",
          f"Check 472p: {_bad472p}。添付は審査者が最初に読む本文なので、欄の値は再現のコマンドの出力そのものにする", blocking=True)


def _self_test() -> int:
    """Run this consumer and the pinned pre-fix consumer on the same read-only tree."""
    import hashlib
    import importlib.machinery
    import importlib.util
    import json
    from pathlib import Path
    from types import SimpleNamespace
    from unittest.mock import patch

    failures = message_version_selftest_errors()  # #5949 word-boundary controls.
    if failures:
        raise AssertionError(f"existing word-boundary controls: {failures}")
    count = 12
    head = ("<!-- SUBMISSION-TARGET: ACD-1.4 -->\n### B.0 Facts for the owner's message\n"
            "ACD-1.4 is the target. ACD-1.4 is attached. ACD-1.4 is under review.\n")
    cases = (
        ("ACD-1.0 will be sent for approval.", True),
        ("ACD-1.0 would be sent for approval.", True),
        ("ACD-1.0 is going to be sent for approval.", True),
        ("ACD-1.0 is to be posted for approval.", True),
        ("ACD-1.0 will have been sent for approval.", True),
        ("ACD-1.0 shall be posted for approval.", True),
        ("ACD-1.0 will be drafted for approval.", True),
        ("ACD-1.0 will be recorded as the submitted text.", True),
        ("ACD-1.0 WILL BE SENT for approval.", True),
        ("\x60ACD-1.0\x60 will be officially sent for approval.", True),
        ("**ACD-1.0** would be publicly posted for approval.", True),
        ("ACD-1.4 will be sent for approval.", False),
        ("ACD-1.0 was sent to the list in August.", False),
        ("ACD-1.0, sent on 2026-08-26, is the earlier text.", False),
        ("ACD-1.0 was recorded on 2026-08-26.", False),
        ("ACD-1.0 was sent in August; ACD-1.4 will be sent for approval.", False),
        ("ACD-1.0 is the text for approval.", True),
    )
    for sentence, expected in cases:
        target, ids, bad = message_version_claims(head + sentence + "\n### B.1 Reference material\n")
        if target != "ACD-1.4" or ids.count(target) < 3 or bool(bad) != expected:
            raise AssertionError(f"prospective context: {sentence}")
        count += 1

    root = Path(__file__).resolve().parents[2]
    fixture = Path(__file__).parent / "fixtures" / "checks_license_entry_before_472o.txt"
    raw = fixture.read_bytes()
    blob = hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()
    if blob != "37d2aadd4abee3cdd50778274cfecaf706c123fb":
        raise AssertionError("pre-fix #5949 consumer fixture has changed")
    loader = importlib.machinery.SourceFileLoader("_entry472o_before", str(fixture))
    spec = importlib.util.spec_from_loader(loader.name, loader)
    before = importlib.util.module_from_spec(spec)
    loader.exec_module(before)

    submission_path = root / "LICENSES" / "ACD-1.0.submission.md"
    read_text = Path.read_text
    original = read_text(submission_path, encoding="utf-8")
    target_match = re.search(r"<!--\s*SUBMISSION-TARGET:\s*(ACD-\d+\.\d+)\s*-->", original)
    marker = "### B.1 "
    if not target_match or original.count(marker) != 1:
        raise AssertionError("real submission fixture target/boundary is missing or ambiguous")
    target = target_match.group(1)
    other = "ACD-1.0" if target != "ACD-1.0" else "ACD-0.9"
    # Real run(ctx), all five blocking sub-checks, only the submission read altered.
    consumer_cases = (
        ("unchanged", "", True, True),
        ("future-will", f"{other} will be sent for approval.", True, False),
        ("future-would", f"{other} would be sent for approval.", True, False),
        ("future-going", f"{other} is going to be sent for approval.", True, False),
        ("past-was", f"{other} was sent on 2026-08-26.", True, True),
        ("past-dated", f"{other}, sent on 2026-08-26, is the earlier text.", True, True),
        ("current-future", f"{target} will be sent for approval.", True, True),
        ("plain-wrong-version", f"{other} is the text for approval.", False, False),
    )
    evidence = []
    # 472n の照合先 (rounds/・本文) と引用の照合を 16 回の consumer で 1 度だけ計算する (2026-12-03・機械層)。1 回の run() は
    #   約 3.4 秒で、うち 2.4 秒が present・0.8 秒が load_sources —— 16 回で CI の Check 489 の上限 60 秒を越えた (run 47126052591)。
    #   どちらも open() で読み、差し替えるのは submission の Path.read_text だけなので、case の間で値は変わらない。
    import verify_dossier_quotations as vdq
    real_load, real_present, loaded, found, loads = vdq.load_sources, vdq.present, {}, {}, []

    def load_once(root=".", cache=True):
        key = (str(root), cache)
        if key not in loaded:
            loads.append(key)
            loaded[key] = real_load(root, cache)
        return loaded[key]

    def present_once(quote, blob):
        # 覚えるのは loaded が持つ blob だけ (2026-12-23・採掘の指摘): id が使い回されないのは blob が loaded に残るから。一時の blob
        #   (at_provenance の present(quote, norm(r.stdout)) のような) は解放の後に同じ id を次の文字列が取りうるので、覚えずに渡す
        if not any(blob is b for b in loaded.values()):
            return real_present(quote, blob)
        key = (quote, id(blob))   # blob は loaded が持ち続けるので id は使い回されない
        if key not in found:
            found[key] = real_present(quote, blob)
        return found[key]
    # 固定した前の consumer の 472l は材料を親の 1 冊 (SUBMISSION-MATERIALS.md) だけから読む。2026-12-23 に親の §1c (OSI の
    #   FAQ の段) を分冊 -CASE へ移したので、前の側には移す前の 1 冊の形 (親 + CASE) で渡す —— 渡さないと前の側だけ 472l が
    #   件数の 8 を割り、472o の対照が 472l の偽の False で落ちる (#12396 の Check 489)。今の側は glob で両方を読む
    materials_path = root / "LICENSES" / "SUBMISSION-MATERIALS.md"
    materials_case_path = root / "LICENSES" / "SUBMISSION-MATERIALS-CASE.md"
    reading = [None]
    for name, sentence, expected_before, expected_after in consumer_cases:
        changed = original.replace(marker, sentence + "\n\n" + marker, 1) if sentence else original

        def substituted_read(path, *args, **kwargs):
            if path == submission_path:
                return changed
            if path == materials_path and reading[0] == "before" and materials_case_path.exists():
                return read_text(path, *args, **kwargs) + "\n" + read_text(materials_case_path, *args, **kwargs)
            return read_text(path, *args, **kwargs)

        for mode, consumer, expected in (("before", before.run, expected_before), ("after", run, expected_after)):
            outcomes = {}

            def check(condition, success, failure, blocking=True):
                if blocking:
                    label = success.split(":", 1)[0]
                    if label in outcomes:
                        raise AssertionError(f"duplicate consumer check: {label}")
                    outcomes[label] = bool(condition)

            reading[0] = mode
            with patch.object(Path, "read_text", substituted_read), patch.object(vdq, "load_sources", load_once), \
                    patch.object(vdq, "present", present_once):
                consumer(SimpleNamespace(ROOT=root, check=check))
            required = {f"Check 472{letter}" for letter in "lmnop"}
            if set(outcomes) != required:
                raise AssertionError(f"{mode}/{name}: consumer checks missing: {outcomes}")
            if outcomes["Check 472o"] != expected or not all(
                    value for key, value in outcomes.items() if key != "Check 472o"):
                raise AssertionError(f"{mode}/{name}: unexpected consumer results: {outcomes}")
            evidence.append({"case": name, "mode": mode, "version_check": outcomes["Check 472o"],
                             "other_blocking_checks": True})
            count += 1
    if read_text(submission_path, encoding="utf-8") != original:
        raise AssertionError("self-test modified the repository submission")
    if loads != [(str(root), False)] or not found:
        raise AssertionError(f"472n の照合先を 1 度だけ読む memo が働いていない: loads={loads}, present={len(found)}")
    print(json.dumps({"consumer_controls": evidence}, ensure_ascii=False))
    print(f"self-test: {count} passed (8 actual consumer cases, before and after)")
    return 0


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Check 472o の限定した時制判定と実 consumer の自己対照")
    parser.add_argument("--self-test", action="store_true", required=True)
    parser.parse_args()
    raise SystemExit(_self_test())
