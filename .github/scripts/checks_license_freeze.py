"""
checks_license_freeze.py — ライセンスの凍結と確定の Check 群 (453 / 490)
(2026-12-23 に checks_license_surfaces.py から切り出した —— 862 / 900 行 (advisory) で、12 月に 13 commit が入っていた。
453 凍結中の提出物 (FROZEN.md が pin した byte) と 490 確定した本文 (確定の作業の誤り) は、どちらも版を確定する日に効く検査で、
run の中の変数を 445 / 451 / 452 と共有しない (AST で数えた)。目録・helper・節は無改変で移した。
dispatch は checks_license_surfaces の直後に置いたので、gate の出力の順は分ける前と同じ。)

Check inventory (Check 45 enforces sync with the `# ── N.` sections in run()):
  453. 凍結中のライセンス提出物が動かないこと。2026-08-24、オーナーが SPDX / OSI へ申請する
       ため「結果を伝えるまでライセンスをそのままにしておいてほしい」と述べた。**「触らない」を
       記憶や善意に委ねない** —— このリポジトリは AI が無限に自走する前提で動いており、次の
       セッションの担当はその会話を見ていない。凍結を git 上の成果物 (`LICENSES/FROZEN.md`) に
       して BLOCKING で縛れば、うっかり触った時点で CI が赤くなる。存在するときだけ有効で、
       解除は FROZEN.md の削除で表す。**回避の抑止**として、sha256 の一致だけでなく**凍結対象
       path の集合**も検証する (対象を表から外せば Check は黙るが、それは実質的な解除である)。
       本文に欠陥を見つけたときの正しい行動は、凍結した本文を直すことではなく、errata に
       記録して次版の草案で直すこと (審査中の差し替えは、審査側が見ているテキストとの乖離を
       生む。2026-11-02 訂正: 旧文は「オーナーへ報告すること」)。 (BLOCKING)
       FREEZE-DATA は完了した一意の表として読み、重複・不正行を拒否し、表外の pin を証拠にしない。入口の pin 件数も同じ表から導く。
       453b: 冒頭で FROZEN TEXT を名乗る版の本文と、あればその記述子・SPDX XML が FREEZE-DATA に pin されていること (2026-11-01)。
  490. 確定した本文が、確定の作業で壊れていないこと (BLOCKING・2026-11-06)。Check 468 は草案しか見ず、
       Check 453 は pin した byte しか見ないので、草案から確定本文を作る手作業の誤りを見る層が無かった。
       490a 1 行目が file 名の版を FROZEN TEXT と名乗る / 490b 題名の版が file 名と一致 / 490c 節が
       直前の版と同じ数だけ連番でそろい END OF TERMS で終わる / 490d 冒頭の語数・条数の申告が直前の版と
       この版の実測に一致 / 490e 冒頭が名指す CHANGELIST がこの版のもので、実在する。
       490f 申請する版 (SUBMISSION-TARGET) の冒頭が提出状況を現在形で述べない (申請した瞬間に偽になり、
       凍結中なので直せない。日付つきの過去形にする・1.1〜1.3 は申請しない版なので現在形のままで正しい)。
"""
import re

from _lib_draft_counts import clause_map


def draft_posting_selftest_errors() -> list[str]:
    """再投稿の並び順で待期が短くならず、選んだ節の根拠だけを見る対照。"""
    import datetime
    import tempfile
    from pathlib import Path
    from unittest.mock import patch
    import prepare_version_freeze as freeze
    old = ("  Changes since the version posted on 2000-01-01:\n"
           "    https://lists.opensource.org/pipermail/license-discuss_lists.opensource.org/2000-January/000001.html\n")
    recent = old.replace("2000-01-01", "2000-01-29").replace("000001.html", "000002.html")
    cases = [("old", old, None), ("recent", recent, "あと 28 日"),
             ("old-first", old + "\n" + recent, "あと 28 日"),
             ("recent-first", recent + "\n" + old, "あと 28 日"),
             ("malformed-later", old + recent.replace("2000-01-29", "not-a-date"), "日付が無い"),
             ("invalid-later", old + recent.replace("2000-01-29", "2000-02-30"), "実在しない"),
             ("future-later", old + recent.replace("2000-01-29", "2000-02-01").replace("2000-January", "2000-February"), "あと 31 日"),
             ("duplicate-latest", old + recent + recent, "一意に選べない"),
             ("no-url-latest", recent.split("\n", 1)[0] + "\n" + old, "同じ節に無い"),
             ("no-posting", "Synthetic unposted draft.\n", "記録が草案の冒頭に無い")]
    problems = []
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        lic = root / "LICENSES"
        lic.mkdir()
        draft = lic / "ACD-1.5-DRAFT.txt"
        with patch.object(freeze, "ROOT", root), patch.object(freeze, "L", lic), patch.object(freeze, "working_draft", return_value=draft):
            for name, header, expected in cases:
                draft.write_text("ACD-1.5 -- DRAFT.\n\n" + header + "\n" + freeze.RULE + "Synthetic body.\n", encoding="utf-8")
                result = freeze.gate_6b(datetime.date(2000, 1, 31))
                if (result != [] if expected is None else not any(expected in item for item in result)):
                    problems.append(f"draft posting self-test {name}: {result}")
    return problems




def freeze_heading_errors(text: str, rows: list[tuple[str, str]]) -> list[str]:
    """FROZEN.md の見出しが FREEZE-DATA の凍結本文集合を名乗っているか調べる。"""
    lines = text.splitlines()
    if not lines:
        return ["FROZEN.md の冒頭見出しが無い"]
    heading_versions = re.findall(r"\bACD-(\d+\.\d+)\b", lines[0])
    data_versions = []
    for _sha, _path in rows:
        _match = re.fullmatch(r"LICENSES/ACD-(\d+\.\d+)\.txt", _path)
        if _match:
            data_versions.append(_match.group(1))
    problems = []
    if not heading_versions:
        problems.append("FROZEN.md の冒頭見出しから凍結版を抽出できない")
    if len(heading_versions) != len(set(heading_versions)):
        problems.append(f"FROZEN.md の冒頭見出しに重複した版がある: {heading_versions}")
    if sorted(heading_versions) != sorted(data_versions):
        problems.append(
            f"見出しの版 {sorted(heading_versions)} / FREEZE-DATA の凍結本文 {sorted(data_versions)}"
        )
    return problems


def freeze_heading_selftest_errors() -> list[str]:
    """見出しだけの版改変を 453e が検出することを確認する。"""
    rows = [("0" * 64, f"LICENSES/ACD-{version}.txt")
            for version in ("1.0", "1.1", "1.2", "1.3", "1.4", "1.5", "1.6")]
    normal = "# ACD-1.0 ACD-1.1 ACD-1.2 ACD-1.3 ACD-1.4 ACD-1.5 ACD-1.6 — 凍結中\n"
    cases = {
        "normal": (normal, False),
        "missing": (normal.replace(" ACD-1.6", ""), True),
        "extra": (normal.replace(" —", " ACD-1.7 —"), True),
        "duplicate": (normal.replace(" —", " ACD-1.6 —"), True),
    }
    problems = []
    for name, (text, should_fail) in cases.items():
        failed = bool(freeze_heading_errors(text, rows))
        if failed != should_fail:
            problems.append(f"freeze heading self-test {name}: failed={failed}")
    return problems

def run(ctx):
    ROOT = ctx.ROOT
    check = ctx.check

    # ── 453. 凍結中のライセンス提出物が動かないこと (BLOCKING) ───────────────────────
    # 2026-08-24、オーナーが SPDX / OSI へ申請するため「結果を伝えるまでライセンスをそのままに
    # しておいてほしい」と述べた。**「触らない」を記憶や善意に委ねない。** このリポジトリは AI が
    # 無限に自走して改善を続ける前提で動いており、**次のセッションの担当はその会話を見ていない**。
    # 凍結を git 上の成果物 (`LICENSES/FROZEN.md`) にして BLOCKING で縛れば、うっかり触った時点で
    # CI が赤くなって止まる。存在するときだけ有効 (解除は FROZEN.md の削除で表す)。
    #
    # **回避の抑止**: sha256 を書き換えれば Check は黙るので、期待値の変更そのものを疑わしい
    # 操作として扱う —— 表の行数と対象 path の集合も pin し、行を減らす/対象を差し替える形の
    # 「実質的な解除」を検出する。本文に欠陥を見つけたときの正しい行動は、凍結した本文を直す
    # ことではなく、errata に記録して次版の草案で直すことである (審査中の差し替えは、審査側が
    # 見ているテキストとの乖離を生む。2026-11-02 訂正: 旧文は「オーナーへ報告すること」)。
    _fz453 = ROOT / "LICENSES" / "FROZEN.md"
    if _fz453.exists():
        import hashlib as _hl453
        from _lib_freeze_data import freeze_rows, freeze_record_selftest_errors
        _txt453 = _fz453.read_text(encoding="utf-8")
        _bad453 = freeze_record_selftest_errors()
        try:
            _rows453 = freeze_rows(_txt453)
        except ValueError as _exc453:
            _rows453 = []
            _bad453.append(str(_exc453))
        # **必須の下限**。ここから*外す*ことは実質的な凍結解除なので禁じる。
        # **足すことは禁じない** —— 版が確定するたびに凍結対象は増える
        # (`REVISION-PROTOCOL.md` §2「1.0 は永久凍結・次版は併置」)。
        # **2026-09-17 に 1.1 を確定させたときに、集合の完全一致がその正当な追加を止めた** ——
        # 集合を凍結していたのは「外させない」ためであって「増やさせない」ためではない。
        # ただし**何でも足せる**ようにはしない: 追加は `LICENSES/ACD-<版>.…` の形に限る
        # (無関係な file を凍結対象へ紛れ込ませると、その file が触れなくなる)。
        _EXPECT453 = {
            "LICENSES/ACD-1.0.txt",
            "LICENSES/ACD-1.0.spdx.xml",
            "LICENSES/ACD-1.0.machine.json",
        }
        _paths453 = {_p for _, _p in _rows453}
        _missing453 = sorted(_EXPECT453 - _paths453)
        if _missing453:
            _bad453.append(
                f"凍結対象が FREEZE-DATA から外されている: {_missing453}。"
                "**対象を外すのは実質的な凍結解除**であり、解除は FROZEN.md の削除で表す"
            )
        # 版の成果物の拡張子だけ (2026-11-12・監査 #182): 旧版は `ACD-<版>.<英字>` の形を全部通し、ドシエの
        #   `FAQ.md` / `errata.md` / `against.md` も凍結対象に足せた。足すと正しい手順で直せない file が増える
        #   確定時点の草案ヘッダの逐語の付録の冊 (議題 91・2026-12-05) も版の記録として固定する (書き換えられない付録)
        _shape453 = re.compile(r"^LICENSES/ACD-\d+\.\d+(?:\.(?:txt|spdx\.xml|machine\.json)|-CHANGELIST-APPENDIX\.md)$")
        _odd453 = sorted(_p for _p in _paths453 - _EXPECT453 if not _shape453.match(_p))
        if _odd453:
            _bad453.append(
                f"凍結対象に版の成果物でない path が入っている: {_odd453}。"
                "**凍結は版のテキストと、その版に付随する機械可読成果物についての約束**である"
            )
        for _h453, _rel453 in _rows453:
            _f453 = ROOT / _rel453
            if not _f453.exists():
                _bad453.append(f"凍結対象が存在しない: {_rel453}")
                continue
            _actual453 = _hl453.sha256(_f453.read_bytes()).hexdigest()
            if _actual453 != _h453:
                _bad453.append(
                    f"{_rel453} が凍結後に変更されている "
                    f"(記録={_h453[:12]}… / 実測={_actual453[:12]}…)"
                )
        check(
            bool(_rows453) and not _bad453,
            f"Check 453: 凍結中のライセンス提出物 {len(_rows453)} 件が申請時点のまま",
            (f"Check 453: 凍結が破られている: {_bad453}。"
             "オーナーが SPDX / OSI へ申請中で、**結果を伝えるまでテキストを動かさない**という"
             "依頼のもとにある (LICENSES/FROZEN.md)。**sha256 を書き換えて Check を黙らせるのは"
             "凍結の趣旨に反する** —— 本文に是正すべき欠陥を見つけた場合でも、凍結した本文は"
             "直さず、LICENSES/ACD-1.0.errata.md に記録して次版の草案で直せ。審査中の差し替えは、"
             "審査側が見ているテキストとの乖離を生む。"
             "解除はオーナーが結果を伝えたときに FROZEN.md を削除して行う"),

            blocking=True,
        )
        # 453e — FROZEN.md 冒頭の版目録と FREEZE-DATA の凍結本文集合を一致させる。
        # 453 系は表の hash と入口の表を検査するが、冒頭見出しだけの版改変を見逃し得る。
        _frozen_text_count453e = sum(
            1 for _sha, _path in _rows453
            if re.fullmatch(r"LICENSES/ACD-\d+\.\d+\.txt", _path)
        )
        _bad453e = freeze_heading_errors(_txt453, _rows453) + freeze_heading_selftest_errors()
        check(
            not _bad453e,
            f"Check 453e: FROZEN.md 冒頭の凍結版目録が FREEZE-DATA の凍結本文 {_frozen_text_count453e} 版と一致",
            f"Check 453e: {_bad453e}。見出しと FREEZE-DATA の集合を同時に更新せよ。",
            blocking=True,
        )
        # 453b — 自分で「FROZEN TEXT」と名乗る版の本文 (と、あればその記述子) が FREEZE-DATA に入っていること。
        #   2026-11-01 の版移行シミュレーション (172 観点の I18) で、1.4 を確定して冒頭に FROZEN TEXT と
        #   書いた `ACD-1.4.txt` を **FREEZE-DATA に足し忘れても何も鳴らない**ことを実測した —— 453 は
        #   列挙された file しか見ないので、凍結を名乗る本文が**黙って編集可能なまま**残る。審査者が依拠する
        #   「stable text」の約束がそこで切れる。宣言 (本文の冒頭) から導出して pin の有無を照合する。
        _unpinned453b = []
        for _t453b in sorted((ROOT / "LICENSES").glob("ACD-*.txt")):
            if _t453b.name.endswith("-DRAFT.txt"):
                continue
            if "FROZEN TEXT" not in _t453b.read_text(encoding="utf-8").split("\n", 1)[0]:
                continue
            _rel453b = f"LICENSES/{_t453b.name}"
            if _rel453b not in _paths453:
                _unpinned453b.append(_rel453b)
            # 付随する成果物 (記述子・SPDX XML) も同じ版の提出物なので、置いたなら pin する
            # (1.0 は 3 点とも pin 済み。SPDX XML は `generate_spdx_license_xml.py --version` で
            # 後の版にも作れるようになった・2026-11-01)。
            for _suf453b in (".machine.json", ".spdx.xml"):
                _art453b = _t453b.with_name(_t453b.name[:-len(".txt")] + _suf453b)
                if _art453b.exists() and f"LICENSES/{_art453b.name}" not in _paths453:
                    _unpinned453b.append(f"LICENSES/{_art453b.name}")
        check(
            not _unpinned453b,
            "Check 453b: 冒頭で FROZEN TEXT を名乗る版の本文と、置いてある記述子・SPDX XML はすべて FREEZE-DATA に入っている",
            (f"Check 453b: 凍結を名乗るのに sha256 が pin されていない: {_unpinned453b}。"
             "**版を確定したら、その本文 (と記述子・SPDX XML) を FROZEN.md の FREEZE-DATA に足す** —— 足さないと"
             "凍結を名乗る本文が黙って編集可能なまま残り、審査者が依拠する stable text の約束が切れる"),
            blocking=True,
        )

    # 453c — FROZEN.md の投稿の記録 (POSTED-VERSION marker) が、凍結した版を名指し、届いた日と公開アーカイブの URL の月が合うこと
    #   (2026-11-23・6d の指摘・fc)。凍結済みの版を出す日の段 6b は `submission_gate.py` が marker から 30 日を数えるので、
    #   marker の形の誤りは提出の日まで見えない。書いた日に止める。本体は submission_gate.posted_problems
    from submission_gate import posted_problems as _pp453c
    _fz453c = ROOT / "LICENSES" / "FROZEN.md"
    _bad453c = _pp453c(_fz453c.read_text(encoding="utf-8")) if _fz453c.exists() else []
    _bad453c += draft_posting_selftest_errors()
    from submission_gate import clock_selftest_errors, decision_selftest_errors
    _bad453c += decision_selftest_errors() + clock_selftest_errors()
    check(not _bad453c, "Check 453c: FROZEN.md の投稿の記録 (POSTED-VERSION) の形が正しい (無ければ照らすものは無い)",
          f"Check 453c: {_bad453c}。段 6b の 30 日は submission_gate.py がこの記録から数える", blocking=True)

    # 453d — 入口 (REVIEWERS.md) の「Check 453 pins the SHA-256 of <N> files」の数と、その段落が列挙する file が、FREEZE-DATA と
    #   一致すること (2026-11-23・cd が見つけ 6d が依頼・fc)。確定の道具は数の語だけを置換するので、1.4 の確定で「twelve」になったのに
    #   列挙は 9 file のままだった (#3950 で手当て)。数・列挙・FREEZE-DATA の三者を照らす
    from checks_license_self_reporting import _NUM_WORDS as _nw453d
    _fz453d = (ROOT / "LICENSES" / "FROZEN.md")
    _rv453d = (ROOT / "LICENSES" / "REVIEWERS.md")
    if _fz453d.exists() and _rv453d.exists():
        _pins453d = {_path.rsplit("/", 1)[-1] for _sha, _path in _rows453}
        _rvt453d = _rv453d.read_text(encoding="utf-8")
        _m453d = re.search(r"pins the SHA-256 of\*?\*? ?(?:\*\*)?([a-z-]+|\d+) files(.*?)(?:none of them|so that an accidental)", _rvt453d, re.S)
        _bad453d = []
        if not _m453d:
            _bad453d.append("REVIEWERS.md に「pins the SHA-256 of <N> files」と列挙の段落が見つからない")
        else:
            _n453d = int(_m453d.group(1)) if _m453d.group(1).isdigit() else _nw453d.get(_m453d.group(1))
            _listed453d = set(re.findall(r"`(ACD-[\w.]+)`", _m453d.group(2)))
            if _n453d != len(_pins453d):
                _bad453d.append(f"数 {_m453d.group(1)} / FREEZE-DATA {len(_pins453d)} 件")
            # 列挙が在れば列挙 = FREEZE-DATA を照らす。列挙が無く FREEZE-DATA を指す形 (6d が Status を 600 語に収めるために
            #   縮めた) なら数だけを照らす。どちらも無ければ何を数えたかが読めないので RED (無いと黙らない)
            if _listed453d and _listed453d != _pins453d:
                _bad453d.append(f"列挙に無い {sorted(_pins453d - _listed453d)} / FREEZE-DATA に無い {sorted(_listed453d - _pins453d)}")
            elif not _listed453d and "FREEZE-DATA" not in _m453d.group(2):
                _bad453d.append("段落が file を列挙せず、FREEZE-DATA も指していない (数の出どころが読めない)")
        # 版の数 (2026-12-23・issue 12447): 入口の「Which text you are looking at」は凍結した版を 2 か所で数える ——
        #   表の頭の「There are <N> frozen texts」と表の後の「All <N> are pinned by SHA-256」。1.5 の確定で前者は手で
        #   six に直り、後者は five のまま 19 日残った (確定の道具は file の数の語しか直していなかった)。両方を FREEZE-DATA
        #   の本文 (ACD-x.y.txt) の数に縛る。どちらかが無くなったら RED (数える文を消すと黙る形にしない)
        _texts453d = sum(1 for _name in _pins453d if re.fullmatch(r"ACD-\d+\.\d+\.txt", _name))
        for _label453d, _pat453d in (("There are <N> frozen texts", r"There are ([a-z-]+|\d+) frozen texts"),
                                     ("All <N> are pinned by SHA-256", r"\bAll ([a-z-]+|\d+) are pinned by SHA-256")):
            _hits453d = re.findall(_pat453d, _rvt453d)
            if not _hits453d:
                _bad453d.append(f"REVIEWERS.md に「{_label453d}」が見つからない (凍結した版の数を述べる文)")
            for _raw453d in _hits453d:
                _got453d = int(_raw453d) if _raw453d.isdigit() else _nw453d.get(_raw453d)
                if _got453d != _texts453d:
                    _bad453d.append(f"「{_label453d}」の {_raw453d} / FREEZE-DATA の凍結本文 {_texts453d} 版")
        check(not _bad453d, f"Check 453d: 入口が述べる pin の数と列挙が FREEZE-DATA の {len(_pins453d)} 件と、凍結した版の数の語が {_texts453d} 版と一致",
              f"Check 453d: {_bad453d}。確定の道具は数の語だけを置換するので、確定の日に列挙へ新しい版の file を足す"
              "（版の数の語は prepare_version_freeze.py の finish() が書き直す）", blocking=True)
        # 表の行 (2026-12-23・議題 149・機械層): 確定の道具は数の語を直すが、「There are <N> frozen texts」の直後の表に
        #   新しい版の行は足さない (12-04 は 1.5 の行を手で足した・finish() は TODO を出すだけ)。語だけが seven になり表が 6 行の
        #   ままでも上の照らしは緑なので、表の行の本文の名を FREEZE-DATA の凍結本文の名と照らす。**札つきの別の check() にする**:
        #   確定の直後は人が行を足すまで必ず RED で、rehearse_version_freeze.py の EXPECTED_BRANCH が札「凍結本文の表の行」で
        #   この RED だけを予期した RED に数える (札の無い数の語の面の RED は予期しない RED のまま)。範囲はその段の後の最初の表
        #   (次の空行まで) —— 同じ file の語数の表にも「| [`ACD-1.4.txt`](ACD-1.4.txt) |」の行が在り、全体を数えると拾いすぎる。
        #   表の書式 (行頭の「| [`ACD-x.y.txt`](…) |」) に依るので、表の形を変えたらこの面も直す
        _names453d = {_name for _name in _pins453d if re.fullmatch(r"ACD-\d+\.\d+\.txt", _name)}
        _rowbad453d, _rows453d = [], []
        _head453d = re.search(r"There are (?:[a-z-]+|\d+) frozen texts[^\n]*\n", _rvt453d)
        if not _head453d:
            _rowbad453d.append("「There are <N> frozen texts」の段が見つからない (表の位置が読めない)")
        else:
            for _line453d in _rvt453d[_head453d.end():].lstrip("\n").split("\n"):
                if not _line453d.strip():
                    break
                _rm453d = re.match(r"\| \[`(ACD-\d+\.\d+\.txt)`\]", _line453d)
                if _rm453d:
                    _rows453d.append(_rm453d.group(1))
            if not _rows453d:
                _rowbad453d.append("「There are <N> frozen texts」の後に凍結本文の表の行が読めない (表の書式が変わったら面も直す)")
            elif sorted(_rows453d) != sorted(_names453d):
                _rowbad453d.append(f"表の行 {sorted(_rows453d)} / FREEZE-DATA の凍結本文 {sorted(_names453d)}")
        check(not _rowbad453d,
              f"Check 453d (凍結本文の表の行): 入口の凍結本文の表の {len(_rows453d)} 行が FREEZE-DATA の凍結本文 {len(_names453d)} 版と一致",
              f"Check 453d (凍結本文の表の行): {_rowbad453d}。確定の PR で新しい版の行を表に足す (確定の道具は TODO を出すだけ・"
              "確定の直後のこの RED は予行が予期する)", blocking=True)

    # ── 490. 確定した本文が、確定の作業で壊れていないこと (BLOCKING) ──────────────────
    # 版の確定は、草案の冒頭を差し替えて本文を別の file へ移す手作業である。Check 468 は草案しか見ず、
    # Check 453 は pin した byte しか見ないので、この手作業の誤りはどの層にも見えなかった。2026-11-06 に
    # 使い捨ての worktree で 1.4 を確定し、誤りを 8 種入れて測ると 7 種が無音だった (最後の節が欠けても、
    # 題名が前の版のままでも緑)。凍結すると直せないので、pin する前に落とす。
    _sep490 = "-" * 80
    _vers490 = []
    for _p490 in (ROOT / "LICENSES").glob("ACD-*.txt"):
        _m490 = re.match(r"ACD-(\d+)\.(\d+)\.txt$", _p490.name)
        if _m490:
            _vers490.append(((int(_m490.group(1)), int(_m490.group(2))), _p490.read_text(encoding="utf-8")))
    _vers490.sort(key=lambda _x: _x[0])

    def _size490(_t):
        _b = _t.split(_sep490, 1)[1] if _sep490 in _t else _t
        return len(_b.split()), len(set(re.findall(r"^  (\d+\.\d+) ", _b, re.M)))

    _sub490 = ROOT / "LICENSES" / "ACD-1.0.submission.md"
    _tm490 = re.search(r"<!-- SUBMISSION-TARGET: (ACD-\d+\.\d+) -->", _sub490.read_text(encoding="utf-8") if _sub490.exists() else "")
    _target490 = _tm490.group(1) if _tm490 else None
    _bad490 = [] if _target490 else ["490f: ACD-1.0.submission.md に SUBMISSION-TARGET marker が無い"]
    for _i490, (_v490, _t490) in enumerate(_vers490):
        if _i490 == 0:
            continue  # 最初の版 (1.0) は冒頭を持たず、本文そのものである
        _vs490 = f"{_v490[0]}.{_v490[1]}"
        _pv490, _pt490 = _vers490[_i490 - 1]
        _ps490 = f"{_pv490[0]}.{_pv490[1]}"
        _first490 = _t490.split("\n", 1)[0]
        if not _first490.startswith(f"ACD-{_vs490} -- FROZEN TEXT.") or "DRAFT" in _first490 or "NOT IN FORCE" in _first490:
            _bad490.append(f"490a: ACD-{_vs490}.txt の 1 行目が自分を確定本文と名乗らない: {_first490[:70]!r}")
        _head490, _, _body490 = _t490.partition(_sep490)
        _title490 = re.search(r"^\s+Version (\d+\.\d+)\s*$", _body490, re.M)
        if not _title490 or _title490.group(1) != _vs490:
            _bad490.append(f"490b: ACD-{_vs490}.txt の題名の版が違う: {_title490.group(1) if _title490 else '無い'}")
        _secs490 = [int(_x) for _x in re.findall(r"^(\d+)\. [A-Z]", _body490, re.M)]
        _psecs490 = len(re.findall(r"^\d+\. [A-Z]", _pt490.partition(_sep490)[2] or _pt490, re.M))
        # 節を組み替えた版 (CLAUSE-MAP が在る版) は、対応表の右の条の最大の節までが在ること (2026-11-24・議題 16: 16 節 → 10 節)
        try:
            _map490 = clause_map(ROOT / "LICENSES", _ps490, _vs490)
        except (OSError, ValueError) as _e490:
            _map490 = {}
            _bad490.append(f"490c: {_e490}")
        if _map490:
            _psecs490 = max((int(_x.split(".")[0]) for _xs in _map490.values() for _x in _xs), default=0)
        if _secs490 != list(range(1, _psecs490 + 1)) or not _body490.rstrip().endswith("END OF TERMS"):
            _bad490.append(f"490c: ACD-{_vs490}.txt の本文が欠けている (節 {_secs490[-1:] or '無し'} / 直前の版 {_psecs490} 節 / 末尾 END OF TERMS)")
        _h490 = " ".join(_head490.split())
        _r490 = re.search(r"ACD-(\d+\.\d+): ([\d,]+) words, (\d+) clauses\. This version: ([\d,]+) words, (\d+) clauses\.", _h490)
        if not _r490:
            _bad490.append(f"490d: ACD-{_vs490}.txt の冒頭に語数と条数の申告が無い")
        else:
            _said490 = (_r490.group(1), int(_r490.group(2).replace(",", "")), int(_r490.group(3)),
                        int(_r490.group(4).replace(",", "")), int(_r490.group(5)))
            _real490 = (_ps490, *_size490(_pt490), *_size490(_t490))
            if _said490 != _real490:
                _bad490.append(f"490d: ACD-{_vs490}.txt の冒頭の申告 {_said490} が実測 {_real490} と違う")
        _cl490 = f"LICENSES/ACD-{_vs490}-CHANGELIST.md"
        if _cl490 not in _h490 or not (ROOT / _cl490).exists():
            _bad490.append(f"490e: ACD-{_vs490}.txt の冒頭が {_cl490} を指していないか、その file が無い")
        if f"ACD-{_vs490}" == _target490 and re.search(r"NOT SUBMITTED|has not been submitted", _head490.replace("\n", " ")):
            _bad490.append(f"490f: 申請する版 ACD-{_vs490} の冒頭が提出状況を現在形で述べる (申請した瞬間に偽になり、凍結中なので直せない)")
    check(
        len(_vers490) >= 2 and not _bad490,
        f"Check 490: 確定した本文 {len(_vers490) - 1} 版の 1 行目・題名・節・語数と条数の申告・CHANGELIST の指し先が実物と合う",
        (f"Check 490: 確定した本文が確定の作業で壊れている: {_bad490 or '版が 2 つ以上見つからない'}。"
         "**凍結して申請すると直せない** —— pin する前に草案から作り直せ"),
        blocking=True,
    )
