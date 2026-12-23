"""ライセンス register の *構造* が機械可読であり続けることを守る Check 群。

   `checks_license_self_reporting.py` から 2026-09-27 に切り出した。**引き金は advisory 予算
   (800 行) だが、割る線は行数ではなく主題で選んだ** —— **あちらは「自己申告した *数* が実測と
   合うか」、ここは「自己申告した *構造* が使える形で在り続けるか」**（列挙・state token・
   反証表の状態）。**読み手も直し方も違う**: 数はふつう申告側を直し、構造は register 側を直す。

   469. 自己申告の「列挙」が、消化した項目で古くならないこと (BLOCKING)
        (a) 460 の face inventory ⟺ 実装 / (b) errata の E-ID ⟺ CHANGELIST /
        (c) READY-TO-SUBMIT.md の「Check N (M 部)」⟺ 実装の下位部 N[a-z] の種類数 (2026-11-03)
   474. 不利な事実の register が、潰すための backlog として機械可読であること (BLOCKING)
   475. 反証表の全行が日付つきの状態を宣言していること (BLOCKING)
  491. register の英語の索引が日本語の索引の写しであること (BLOCKING・2026-11-06)。審査者が読むのは英語の索引で、
        項目を足すと片方だけ増える形なので、ID の集合と重大度の一致を見る。
        あわせて objection-map が against.md の最大番号に追いついているかを ADVISORY で出す。読んで
        「足す反論は無い」と判断して数を上げるだけの増分も正当なので、止めない。
        ただし追随の申告は実在する同一の ID を指す必要があり、未存在・矛盾・読めない番号は BLOCKING。
"""

import ast
import io
import re
from _lib_dossier import against_text, errata_text  # register (against) の file の一覧は 1 か所
from _lib_material_references import named_register_references, material_reference_examples
import tokenize

from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]



def objection_map_progress(text, register_ids):
    """Validate the claimed progress ID; age remains an advisory question.

    The literal status marker names an existing register entry. Repeated
    declarations may agree, but conflicting or unreadable declarations do not
    establish one progress position. This does not prove that anyone read it.
    """
    known = set(register_ids)
    markers = list(re.finditer(r"last caught up at\b", text))
    problems, values = [], []
    if not markers:
        problems.append("objection-map に last caught up at #N の申告が無い")
    for marker in markers:
        found = re.match(r"\s+#([1-9][0-9]*)(?=$|[\s,;:)\]\x60]|[.!?](?:$|\s))",
                         text[marker.end():])
        if not found:
            problems.append("objection-map の追随番号を正の整数として読めない")
        else:
            values.append(int(found.group(1)))
    if len(set(values)) > 1:
        problems.append(f"objection-map の追随番号が矛盾する: {sorted(set(values))}")
    if not known:
        problems.append("不利な事実の register の番号を読めない")
    unknown = sorted(set(values) - known)
    if unknown:
        problems.append(f"objection-map が実在しない不利な事実まで追随済みと述べる: {unknown}")
    return (values[0] if values and not problems else None), problems


# 469 (c) の文字列リテラルの読み (_lits469c) を中身で覚える。中身が同じなら token も同じ (2026-12-23・機械層)
_LITS469C: dict = {}

def run(ctx):
    check = ctx.check
    errors, warnings = ctx.errors, ctx.warnings
    warnings = ctx.warnings          # Check 385: bare append を使うので明示的に束縛する
    _L460 = ROOT / "LICENSES"        # 切り出し元と同じ名前を保つ (移した本文を書き換えないため)

    # ── 469. 自己申告の「列挙」が、消化した項目で古くならないこと (BLOCKING) ──────────────
    # Check 460 は「数」を、本 Check は「列挙」を実測と突き合わせる。列挙は減る側へ drift する
    # ので、「増えたか」を見る習慣では永久に検出できない。
    _bad469 = []
    _impl469, _erids = set(), set()

    # (a) face inventory (docstring) ⟺ 実装
    _self469 = (ROOT / ".github" / "scripts" / "checks_license_self_reporting.py")
    if not _self469.exists():
        check(False, "", "Check 469: self-reporting module が無い — face 照合を skip" + " —— file を改名・分冊・移動したなら、同じ PR でこの Check が読む path を直す (黙って skip しない・議題 45)", blocking=True)
    else:
        _src469 = _self469.read_text(encoding="utf-8")
        _doc469 = _src469.split('"""')[1] if _src469.count('"""') >= 2 else ""
        # 460 の inventory ブロックだけを見る (469 自身の (a)/(b) を拾わないため = 自己参照回避)
        _m469 = re.search(r"^  460\..*?(?=^  \d+\.)", _doc469, re.S | re.M)
        # **範囲の言及は entry ではない** —— 初版は `(a)〜(p)` の端点まで「宣言済み」と数え、
        # **(p) の記述を丸ごと消しても緑だった**（動機になった drift を素通り）。
        # 前後が波ダッシュのものを落とす。
        # **entry は `(x) **` の形だけ** (2026-11-12・監査 #4 / #146): 旧版は区間のどこかの `(x)` を
        #   すべて宣言と数え、別の face の説明の中の「face (a) は」「(p) は正本を」が、その face の
        #   entry を消しても宣言を満たした。entry はどれも `(x) **見出し**` で始めるので、太字が続く
        #   ものだけを宣言とし、同じ字の entry が 2 つあれば RED にする
        _ent469 = Counter(re.findall(r"\(([a-z])\) \*\*", _m469.group(0))) if _m469 else Counter()
        _decl469 = set(_ent469)
        # **実装は `_bad460.append` の呼び出しで数える** (2026-11-12・監査 #5 / #145): 旧版はコメント行
        #   `# (x)` があれば実装と数え、face の唯一の append を `pass` にしてもコメントが残るので緑だった。
        #   face のコメントから次の face のコメント (最後は Check 460 の check 呼び出し) までの区間に、
        #   AST 上の `_bad460.append(...)` が 1 つも無い face は実装と数えない
        _cm469 = [(i + 1, mm.group(1)) for i, _ln in enumerate(_src469.splitlines())
                  for mm in [re.match(r"^\s{8}# \(([a-z])\)", _ln)] if mm]
        _impl469, _empty469 = set(), []
        try:
            _tree469 = ast.parse(_src469)
        except SyntaxError as _e469:
            _tree469 = None
            _bad469.append(f"(a) checks_license_self_reporting.py を parse できない ({_e469.msg}:{_e469.lineno})")
        if _tree469 is not None:
            _app469 = sorted(_c.lineno for _c in ast.walk(_tree469)
                             if isinstance(_c, ast.Call) and isinstance(_c.func, ast.Attribute)
                             and _c.func.attr == "append" and isinstance(_c.func.value, ast.Name)
                             and _c.func.value.id == "_bad460")
            _end469 = min((_c.lineno for _c in ast.walk(_tree469)
                           if isinstance(_c, ast.Call) and isinstance(_c.func, ast.Name) and _c.func.id == "check"
                           and _c.args and isinstance(_c.args[0], ast.UnaryOp)
                           and isinstance(_c.args[0].operand, ast.Name) and _c.args[0].operand.id == "_bad460"),
                          default=None)
            if _end469 is None:
                _bad469.append("(a) Check 460 の check(not _bad460, …) 呼び出しが見つからない")
            for _k469, (_ln469, _x469) in enumerate(_cm469):
                _hi469 = _cm469[_k469 + 1][0] if _k469 + 1 < len(_cm469) else (_end469 or 0)
                if any(_ln469 < _a < _hi469 for _a in _app469):
                    _impl469.add(_x469)
                else:
                    _empty469.append(_x469)
        if _empty469:
            _bad469.append(f"(a) face のコメントはあるが、その区間に _bad460.append が無い: {sorted(_empty469)}")
        _dup469 = sorted(_x for _x, _c in _ent469.items() if _c > 1)
        if _dup469:
            _bad469.append(f"(a) 同じ字の face の entry が docstring に 2 つ以上ある: {_dup469}")
        if not _m469:
            _bad469.append("(a) docstring から Check 460 の inventory ブロックを取り出せない")
        elif _decl469 != _impl469 and not _empty469:
            _bad469.append(
                f"(a) face の列挙と実装が食い違う: 宣言のみ {sorted(_decl469 - _impl469)} / "
                f"実装のみ {sorted(_impl469 - _decl469)} "
                f"(宣言 {len(_decl469)} 面 / 実装 {len(_impl469)} 面)")

    # (b) errata の E-ID ⟺ CHANGELIST §1 表、かつ CHANGELIST 内部で状態が矛盾しないこと
    _er469 = _L460 / "ACD-1.0.errata.md"
    # **版を決め打ちしない（2026-09-18 に直した）。** 1.1 を確定させて作業場が 1.2 へ移ると、
    # **1.2 の表に載せた errata が「CHANGELIST に無い」と報告される。**
    # Check 464 と同じ形の欠陥で、**確定手順が列挙していた「版に紐づく Check」に両方とも
    # 入っていなかった** —— **列挙は、列挙した時点で見えていたものしか含まない。**
    _cls469 = sorted(_L460.glob("ACD-*-CHANGELIST.md"))
    if not (_er469.exists() and _cls469):
        # 必須文書の欠落を warning にしない (Check 460 と同じ理由・2026-11-01)。
        check(False, "Check 469: errata / changelist",
              "Check 469: errata か CHANGELIST が見つからない — (b) 状態照合が skip される。"
              "改名したなら本 Check の読み先も直せ", blocking=True)
    else:
        _ert = errata_text(_L460)
        _clt = "\n".join(_p.read_text(encoding="utf-8") for _p in _cls469)
        _erids = set(re.findall(r"^\|\s*\*{0,2}(E\d+)\*{0,2}\s*\|", _ert, re.M))
        _rows469 = dict(re.findall(r"^\|\s*\*{0,2}(E\d+)\*{0,2}\s*\|(.*)$", _clt, re.M))
        if not _erids:
            _bad469.append("(b) errata.md から E-ID を 1 件も取り出せない")
        if _erids != set(_rows469):
            _bad469.append(
                f"(b) errata.md と CHANGELIST の E-ID が対応しない: "
                f"errata のみ {sorted(_erids - set(_rows469))} / "
                f"CHANGELIST のみ {sorted(set(_rows469) - _erids)}")

        # 状態語彙: settled = もう動かないと述べたもの / pending = まだと述べたもの
        #   2026-11-09 (Check の監査 #7 / #19): CHANGELIST は同じ状態を「閉じた」(34 回)「入った」「未反映」とも書く
        _settled469 = ("反映済み", "直さないと決めた", "狭めないと決めた", "触らない", "閉じた", "入った")
        _pending469 = ("未着手", "まだ見ていない", "反映予定", "未反映")

        def _ids_on(line):
            """1 行が状態を述べている E-ID 集合 (E6〜E10 のような範囲も展開する)。"""
            # 前に英字が無いものだけを E-ID とする (2026-11-04・portfolio-25 の報告): bb の反例番号
            #   「CE10」の中の E10 を拾い、E10 が「反映済み」と「未着手」で矛盾していると誤って RED にした。
            got = set(re.findall(r"(?<![A-Za-z])E(\d+)", line))
            for a, b in re.findall(r"(?<![A-Za-z])E(\d+)\s*[〜～–-]\s*E?(\d+)", line):
                got |= {str(n) for n in range(int(a), int(b) + 1)}
            return {"E" + n for n in got}

        # 状態の語は、それを述べている E-ID にだけ割り当てる (2026-11-11・監査 #8)。行ごとに分類すると、
        #   両方の語を持つ行は行の全 E-ID が "both" になり、「E12 は未着手（E3 は反映済み）」の未着手が
        #   {both, settled} に埋もれて矛盾の組から消えた。E-ID を最初のセルに持つ行は、各セルの語を
        #   その行の E-ID に、セルの中で別の E-ID の後に続く語はその E-ID に割り当てる。
        #   それ以外の行は、片方の語彙だけなら従来どおり行の全 E-ID に、両方なら同じ規則で割り当てる。
        #   1 つの E-ID が同じ行で両方を受けたら "both" (「前の状態 / 当てた結果」の表の行)。
        _id469 = r"(?<![A-Za-z])E\d+(?:\s*[〜～–-]\s*E?\d+)?"
        _grp469 = re.compile(_id469 + r"(?:\s*(?:[/,、・+＋]|and|と|及び)?\s*" + _id469 + r")*")

        def _words469(seg):
            return ({"s"} if any(w in seg for w in _settled469) else set()) | (
                {"p"} if any(w in seg for w in _pending469) else set())

        def _states_on(line):
            """1 行について {E-ID: 受けた語彙 {'s','p'}}。"""
            _w = _words469(line)
            if not _w:
                return {}
            _key = re.match(r"^\|\s*\*{0,2}(E\d+)\*{0,2}\s*\|", line)
            if not _key and len(_w) == 1:
                return {i: set(_w) for i in _ids_on(line)}
            _out = {}
            _cells = re.split(r"(?<!\\)\|", line) if line.startswith("|") else [line]
            if _key:
                _cells = _cells[2:]
            for _cell in _cells:
                _ms = list(_grp469.finditer(_cell))
                _owner = {_key.group(1)} if _key else (_ids_on(_ms[0].group(0)) if _ms else set())
                _pos = 0
                for _mm in _ms + [None]:
                    _seg = _cell[_pos:_mm.start()] if _mm else _cell[_pos:]
                    for i in _owner:
                        if _words469(_seg):
                            _out.setdefault(i, set()).update(_words469(_seg))
                    if _mm:
                        _owner, _pos = _ids_on(_mm.group(0)), _mm.end()
            return _out

        _claim469 = {}
        for raw in _clt.splitlines():
            line = raw.strip()
            if line.startswith(">"):      # 引用は現在の主張ではない (#977 と同じ線引き)
                continue
            for i, _w in _states_on(line).items():
                _claim469.setdefault(i, set()).add("both" if _w == {"s", "p"} else
                                                   "settled" if _w == {"s"} else "pending")
        for i in sorted(_claim469, key=lambda x: int(x[1:])):
            # 部分集合で見る (2026-11-12・監査 #147): 等号は、別の行で "both" を受けた E-ID の
            #   {settled, pending, both} を矛盾の組から外していた
            if {"settled", "pending"} <= _claim469[i]:
                _bad469.append(
                    f"(b) {i} の状態が file 内で矛盾している (ある行は決着済み / 別の行は未着手)")
        # errata の冒頭が閉じたと述べる E-ID は、CHANGELIST で未着手だけを述べてはならない (2026-11-09・監査 #6):
        #   状態の行が 1 つしか無い E-ID は、それを未着手へ書き換えても矛盾の組が作れず黙って通った
        _cl469 = re.search(r"of them \(([^)]*)\) are closed", _ert)
        _closed469 = set(re.findall(r"E\d+", _cl469.group(1))) if _cl469 else set()
        if not _cl469:
            _bad469.append("(b) errata.md の冒頭の「N of them (E…) are closed」が読めない")
        for i in sorted((i for i in _claim469 if _claim469[i] == {"pending"} and i in _closed469), key=lambda x: int(x[1:])):
            _bad469.append(f"(b) {i} は errata が閉じたと述べるのに、CHANGELIST は未着手だけを述べている")

    # (c) READY-TO-SUBMIT.md の「Check N (M 部)」⟺ その Check の区間に現れる下位部 N[a-z] の種類数
    #   portfolio-25 の提案 (2026-11-03)。「機械的に担保されていること」と名乗る表が、451 に
    #   451d (10-17)・451e (11-01) を足したあとも「3 部」のままだった (#2331 で是正)。部の列挙は
    #   足されても申告側が追従しない —— 自分の数を機械で担保していない面だった。
    #   区間 = `# ── N.` から次の `# ── <数字>` まで (全 Check module を横断)。
    _rts469 = _L460 / "READY-TO-SUBMIT.md"
    # 全角の括弧も読む (2026-11-09・監査 #10): 日本語の文書は全角の括弧で書かれ、`Check 445（9 部）` の行は
    #   黙って落ち、行が減っても「1 行は在る」の床しか無かった。「部」の数を述べる行で読めないものも RED
    _rts469t = _rts469.read_text(encoding="utf-8") if _rts469.exists() else ""
    _rows469c = re.findall(r"Check (\d+) ?[(（](\d+) ?部[)）]", _rts469t)
    _stray469c = [_l[:40] for _l in _rts469t.splitlines() if re.search(r"Check \d+\D{0,4}\d+ ?部", _l)
                  and not re.search(r"Check \d+ ?[(（]\d+ ?部[)）]", _l)]
    if not _rows469c:
        _bad469.append("(c) READY-TO-SUBMIT.md から「Check N (M 部)」を 1 件も取り出せない")
    if _stray469c:
        _bad469.append(f"(c) READY-TO-SUBMIT.md に読めない部数の申告がある: {_stray469c}")
    _srcs469c = [ROOT / ".github" / "scripts" / "check_repository_consistency.py"] + sorted(
        (ROOT / ".github" / "scripts").glob("checks_*.py"))
    _txt469c = [_f.read_text(encoding="utf-8") for _f in _srcs469c if _f.exists()]

    def _lits469c(_t):
        """[(行番号, 文字列リテラルの中身)]。コメントは token にならないので数えない。
        3.12 の f-string は FSTRING_START の直後の FSTRING_MIDDLE が先頭になる。
        中身だけで決まるので、同じ中身は 1 度だけ token に割る (_LITS469C・2026-12-23・機械層): run を 13 回呼ぶ 489 の
        --self-test-objection-progress で、76 本の scripts を毎回割るのが run の時間の 3 分の 2 だった。"""
        if _t in _LITS469C:
            return _LITS469C[_t]
        _out, _prev = [], None
        try:
            for _tk in tokenize.generate_tokens(io.StringIO(_t).readline):
                if _tk.type == tokenize.STRING:
                    _out.append((_tk.start[0], re.sub(r"^[rRbBuUfF]{0,2}(\"\"\"|'\'\'|\"|')", "", _tk.string)))
                elif _prev is not None and _prev.type == getattr(tokenize, "FSTRING_START", -1) \
                        and _tk.type == getattr(tokenize, "FSTRING_MIDDLE", -1):
                    _out.append((_tk.start[0], _tk.string))
                _prev = _tk
        except (tokenize.TokenError, SyntaxError):
            pass
        _LITS469C[_t] = _out
        return _out

    _lit469c = [_lits469c(_t) for _t in _txt469c]
    for _n, _m in _rows469c:
        # 部は「その部の名前で始まる文字列」を持つものだけを数える (2026-11-11・監査 #9): check() の
        #   名前と失敗文 (`Check 451a: …`) か、共有の違反一覧に足す文 (`451e: …`)。区間の全文から
        #   `N[a-z]` を拾うと、451e の実装を丸ごと消してもコメントと 451d の OK 行の「(451e の対象 …)」が
        #   残って 6 部のまま緑だった
        _parts = set()
        for _t, _lits in zip(_txt469c, _lit469c):
            for _sec in re.finditer(r"^\s*# ── " + _n + r"\..*?(?=^\s*# ── \d|\Z)", _t, re.S | re.M):
                _l0 = _t.count("\n", 0, _sec.start()) + 1
                _l1 = _l0 + _sec.group(0).count("\n")
                _parts |= {_mm.group(1) for _ln, _s in _lits if _l0 <= _ln <= _l1
                           for _mm in [re.match(r"(?:Check )?" + _n + r"([a-z]):", _s)] if _mm}
        if len(_parts) != int(_m):
            _bad469.append(f"(c) READY-TO-SUBMIT.md は「Check {_n} ({_m} 部)」と述べるが、実装の区間に在る下位部は "
                           f"{len(_parts)} 種 {sorted(_parts)}")
    check(
        not _bad469,
        "Check 469: 自己申告の列挙が実装・現物と一致 "
        f"(Check 460 の face {len(_impl469)} 面 / errata {len(_erids)} 件 / 部数の申告 {len(_rows469c)} 行)",
        ("Check 469: 自己申告の「列挙」が古い: " + "; ".join(_bad469) +
         "。**列挙は項目を消化するたびに古くなり、消化しているその瞬間こそ列挙を見ていない。**"
         "数と違って減る側へ drift するので「増えたか」では検出できない ——"
         "**成果物から導出し直せ** (実測 2026-09-13: §0.7 が 7 件を『まだ見ていない』と述べ、"
         "うち 6 件は既に閉じていた)"),
        blocking=True,
    )

    # ── 474. 不利な事実の register が、潰すための backlog として機械可読であること ─────────
    #   **steward 明言（2026-09-23）: 「ライセンス全てを敵対的検証して貰ってるのは、全て潰す
    #   ためです。経過で増減するのは問題無いです。最終的に全て潰してください。」**
    #   **にもかかわらず 219 entry のどれにも状態欄が無く、開いている項目を導出できなかった。**
    #   実測すると `Status` 欄の判定語は **140 種**あり、**69 entry は太字ですらない** ——
    #   **散文からは確信を持って分類できない。無い field は作るしかない。**
    #   **⚠ 件数は宣言しない。** この Check の OK 行が唯一の集計であり、**現物から導出する。**
    #   宣言を置くと、消化しているその瞬間に古くなる（Check 469 が記録している class）。
    _V474 = ("CLOSED", "TEXT", "DOSSIER", "EXTERNAL", "TRADE", "OPEN", "UNTRIAGED")
    _p474 = ROOT / "LICENSES" / "ACD-1.0.against.md"
    if _p474.exists():
        _t474 = against_text(ROOT / "LICENSES")
        # 行は「番号で始まる行」を全部拾い、`| N |` の形でなければ RED にする。太字の番号の行は
        #   以前の正規表現に見えず、状態の欄が無くても集計から黙って落ちていた (460 (e) と 491 も同じ形で数える)。
        #   セルは `\|` を除いて分ける。本文の `\|` で止まる `[^|]*` は #162 を 474b から外していた。
        #   番号の重複も RED: dict は後の行で前の行を上書きし、開いた entry が集計から消えていた。
        def _cells474(_row):
            _r = _row.strip()[1:]
            _r = _r[:-1] if _r.endswith("|") and not _r.endswith("\\|") else _r
            return [_x.strip() for _x in re.split(r"(?<!\\)\|", _r)]
        _bad474, _seen474, _rows474 = material_reference_examples()[0], {}, []
        for _l in _t474.splitlines():
            _m = re.match(r"^\s{0,3}\|\s*\**\s*(\d+)\s*\**\s*\|", _l)
            if not _m:
                continue
            _n = _m.group(1)
            if not _l.startswith(f"| {_n} |"):
                _bad474.append(f"#{_n}: 番号のセルを `| {_n} |` と書いていない (460 (e) と 491 はこの形で数える)")
                continue
            if _n in _seen474:
                _bad474.append(f"#{_n}: 番号が重複している (後の行が前の行を集計から消す)")
                continue
            _c = _cells474(_l)
            _st = _c[2] if len(_c) >= 3 else ""
            _tok = re.findall(r"\*\*\[([A-Z]+)\]\*\*", " | ".join(_c[1:]))
            if len(_tok) != 1:
                _bad474.append(f"#{_n}: state token が {len(_tok)} 個 (ちょうど 1 個にせよ)")
                continue
            if not re.match(r"\*\*\[[A-Z]+\]\*\*", _st):
                _bad474.append(f"#{_n}: state token が Status 欄の先頭に無い")
                continue
            if _tok[0] not in _V474:
                _bad474.append(f"#{_n}: 未知の state token {_tok[0]!r} (語彙は {_V474})")
                continue
            _seen474[_n] = _tok[0]
            _rows474.append((_n, _tok[0], _st))
        # 番号は 1 から連番 (行を 900 へ書き換えると欠番と飛んだ最大が残り、460 (e) / 491 の「最新 #N」が狂う)
        _ints474 = sorted(int(_x) for _x in _seen474)
        if _ints474 and _ints474 != list(range(1, len(_ints474) + 1)):
            _bad474.append(f"番号が 1 から連番でない (欠番 {sorted(set(range(1, _ints474[-1] + 1)) - set(_ints474))[:5]} / 最大 {_ints474[-1]} / 行 {len(_ints474)})")
        # 凡例は語彙を過不足なく挙げる (使っていない OPEN / UNTRIAGED も、使ってよい語として載せる)
        _leg474 = set(re.findall(r"\*\*`\[([A-Z]+)\]`\*\*", _t474))
        if _leg474 != set(_V474):
            _bad474.append(f"凡例と語彙が食い違う: 凡例に無い {sorted(set(_V474) - _leg474)} / 語彙に無い {sorted(_leg474 - set(_V474))}")
        # ── 474b: `EXTERNAL` と `TRADE` は「我々に何ができるか」を必ず述べること ───────────
        #   **外部依存を「待ち」ではなく作業へ変える唯一の形は、各件に *我々にできることは
        #   ここまで* と書くことである**（steward 2026-09-23「最終的に全て潰してください」)。
        #   **書かれていない `EXTERNAL` は、記録の形をした「待ち」である。**
        #   `TRADE` は直すものが無い区分なので、代わりに**合否**（立場を述べ切れているか）を書く。
        #   ⚠ **初回の自動導出では 48 件が無記載だった**。埋める過程で、**5 件は分類そのものが
        #   誤っており（我々の側の作業を外部依存と読んでいた）**、そちらも訂正した ——
        #   **「外部依存」に見えるものの中に我々の作業が混じっていることが、待ちを作る。**
        _need474b = ("潰し方", "合否", "我々にできる", "我々の側でできる")
        _bad474b = [f"#{_n} ({_k})" for _n, _k, _st in _rows474
                    if _k in ("EXTERNAL", "TRADE") and not any(_w in _st for _w in _need474b)]
        if _bad474b:
            _bad474.append(
                f"`EXTERNAL` / `TRADE` なのに「我々に何ができるか」が書かれていない: {_bad474b}"
                " —— **書かれていない外部依存は、記録の形をした「待ち」である**")
        # ── 474c: 提出の材料の「先に自分から名指す反論」の表は、引く #N の今の状態を、参照の直後に印で持つこと ──
        #   50 の提案 (2026-11-15)。#3091 で §2 の表に足した #326 の行は、数時間後に 30 が #326 を [CLOSED] にした
        #   (反論の読みが外れていた) ことで古くなり、手で気づいて #3115 で直した。「閉じたら印」だけでは足りない ——
        #   register の [CLOSED] は「本文で答えた」(#110・#133) の意味でも使うので、印の有無では古さを区別できない。
        #   そこで、表の行が引く #N (1 列目の括弧の #N と 3 列目の `against.md` #N) の直後に `・**[状態]**` を置き、
        #   それが register の今の状態と一致することを見る。状態が変われば行が RED になり、行を読み直す合図になる。
        #   REVIEWERS の表は有利な記録の表で、#N の閉じ方の意味が違うので対象外 (50 の判断)
        # 材料は分冊しうる (2026-11-29・7f が §2 の表を SUBMISSION-MATERIALS-*.md へ出す案): どの冊に §2 が在っても読む
        #   見出しを元の冊に残して表を分冊へ置くと、最初に当たった節 (表の無い方) だけを読んで #N を 0 と数え黙る (7f の問い・2026-11-29)。
        #   冊ごとに §2 の節を全部読み、表の #N の合計が 0 なら RED にする (見出しは在るが表を読めない形を緑で通さない)
        _secs474c = [_m.group(0) for _p in sorted((ROOT / "LICENSES").glob("SUBMISSION-MATERIALS*.md"))
                     for _m in re.finditer(r"^## 2\. 先に自分から名指す.*?(?=^## |\Z)", _p.read_text(encoding="utf-8"), re.M | re.S)]
        _sec474c = "\n".join(_secs474c)
        _kind474c = {_n: _k for _n, _k, _st in _rows474}
        _n474c = 0
        if not _sec474c:
            _bad474.append("474c: SUBMISSION-MATERIALS.md の「## 2. 先に自分から名指す…」の節を読めない")
        else:
            for _l in _sec474c.splitlines():
                if not _l.startswith("|") or _l.startswith(("| 反論", "| :--")):
                    continue
                _c = _cells474(_l)
                _hits = [(_m, _c[0]) for _m in re.finditer(r"#(\d+)(?!\d)", _c[0])]
                if len(_c) > 2:
                    _hits += [(_m, _c[2]) for _m in named_register_references(_c[2])]
                for _m, _cell in _hits:
                    _n474c += 1
                    _r, _k = _m.group(1), _kind474c.get(_m.group(1))
                    _tok = re.match(r"(?:・| )\*\*\[([A-Z]+)\]\*\*", _cell[_m.end():])
                    if _k is None:
                        _bad474.append(f"474c: SUBMISSION-MATERIALS §2 の表が register に無い #{_r} を引く: {_c[0][:40]!r}")
                    elif not _tok or _tok.group(1) != _k:
                        _bad474.append(f"474c: SUBMISSION-MATERIALS §2 の表の #{_r} の直後の印が "
                                       f"{'無い' if not _tok else '[' + _tok.group(1) + ']'} / register は [{_k}] —— "
                                       f"状態が変わったなら行の答えを読み直してから印を直す: {_c[0][:40]!r}")
            if _n474c == 0:
                _bad474.append("474c: SUBMISSION-MATERIALS の §2 の節は在るが、表の #N を 1 件も読めない (表を別の冊へ移したか、行の形が変わった)")
        _cnt474 = {k: sum(1 for v in _seen474.values() if v == k) for k in _V474}
        _open474 = sum(v for k, v in _cnt474.items() if k != "CLOSED")
        check(
            not _bad474 and _seen474,
            ("Check 474: register が backlog として機械可読 —— "
             + " / ".join(f"{k} {_cnt474[k]}" for k in _V474)
             + f" (閉じていない = {_open474} / 全 {len(_seen474)}・474c 材料の表が引く #N {_n474c})"),
            (f"Check 474: {_bad474}。**この register は記録ではなく潰すための backlog である**"
             "（steward 2026-09-23）。**各 entry は `Status` 欄の先頭に state token を"
             "ちょうど 1 つ持つこと。** 分類できないものを勝手に `CLOSED` にせず "
             "`[UNTRIAGED]` を使え ——**未分類の数を見せるほうが潰せる**"),
            blocking=True,
        )
    else:
        # 対象が無いのに黙って skip しない (2026-11-02): 改名・移動を正しく済ませると他の Check は全部緑のまま、
        # ここだけが OK も ERROR も出さずに消える (460 / 469 で踏んだ形)。
        check(False, "Check 474: 対象ファイル",
              f"Check 474: 検査対象 {_p474.relative_to(ROOT).as_posix()} が無い —— 改名・移動したならこの Check の参照先を直す (黙って skip しない)")

    # ── 475. 反証表の全行が日付つきの状態を宣言していること (BLOCKING) ──────────────
    #   表自身が「観測が来たら、まずここを見る」と述べているのに、それを見る層が無かった。
    #   **強制できるのは「状態が宣言されていること」まで** —— 条件が満たされたかは世界に
    #   ついての判断で機械には見えない。鮮度の閾値は置かない（日数で赤くすると CI が腐る）。
    _as475 = ROOT / "LICENSES" / "AS-OF.md"
    if _as475.exists():
        _t475 = _as475.read_text(encoding="utf-8")
        # 在庫表と混ぜず、コード外の反証表を空行まで読む。後続の同見出し表も落とさない。
        from _lib_refutation_state import inspect_refutation_table, refutation_state_selftest_errors
        _n475, _bad475 = inspect_refutation_table(_t475)
        _bad475 += refutation_state_selftest_errors()
        check(
            bool(_n475) and not _bad475,
            f"Check 475: 反証表の全 {_n475} 行が日付つきの状態を宣言",
            (f"Check 475: 反証表の行が状態を宣言していない: {_bad475 or '行が 0 件 —— 走査が対象を見失っている'}。"
             "**この表は「観測が来たら、まずここを見る」と自分で述べている**のに、"
             "見る層が無かった（#192: 条件が満たされてから 9 日間 / #225 の掃引で 2 例目）。"
             "**⚠ 本 Check が防ぐのは「行が無言のまま古くなる」ことだけで、「気づかない」ことは防げない。** "
             "状態の印と ISO 日付を置け"),
            blocking=True)
    else:
        # 対象が無いのに黙って skip しない (2026-11-02): 改名・移動を正しく済ませると他の Check は全部緑のまま、
        # ここだけが OK も ERROR も出さずに消える (460 / 469 で踏んだ形)。
        check(False, "Check 475: 対象ファイル",
              f"Check 475: 検査対象 {_as475.relative_to(ROOT).as_posix()} が無い —— 改名・移動したならこの Check の参照先を直す (黙って skip しない)")

    # ── 491. register の英語の索引が日本語の索引の写しであること (BLOCKING) ───────────────
    #   英語の審査者が読むのは冒頭の索引で、日本語の索引は下に在る。項目を足すと片方だけ増える。
    from _lib_bottleneck_indexes import bottleneck_indexes, bottleneck_index_examples
    _br491 = _L460 / "ACD-OSI-BOTTLENECKS.md"
    _t491 = _br491.read_text(encoding="utf-8") if _br491.exists() else ""
    #   ID の重複も RED: dict は後の行で前の行を上書きし、上に置いた古い行が差にも件数にも出なかった。
    _enl491, _jal491, _bad491 = bottleneck_indexes(_t491)
    _bad491.extend(bottleneck_index_examples()[0])
    _en491, _ja491 = dict(_enl491), dict(_jal491)
    _dup491 = sorted({_b for _l491 in (_enl491, _jal491) for _b, _ in _l491 if [_x for _x, _ in _l491].count(_b) > 1})
    _diff491 = sorted((_b, _en491.get(_b), _ja491.get(_b)) for _b in set(_en491) | set(_ja491)
                      if _en491.get(_b) != _ja491.get(_b))
    check(
        len(_en491) >= 10 and not _diff491 and not _dup491 and not _bad491,
        f"Check 491: register の英語の索引 {len(_en491)} 項目が日本語の索引と ID・重大度で一致",
        (f"Check 491: register の 2 つの索引が食い違う (項目 {len(_en491)} / 差 (ID, 英語, 日本語) {_diff491} / 重複した ID {_dup491} / 読取エラー {_bad491})。"
         "**審査者が読むのは英語の索引である。** 項目を足したら両方へ書け"),
        blocking=True,
    )
    _om491 = _L460 / "ACD-1.0.objection-map.md"
    _ag491 = _L460 / "ACD-1.0.against.md"
    _ids491 = {int(_n) for _n in re.findall(r"^\| (\d+) \|", against_text(_L460), re.M)} if _ag491.exists() else set()
    _top491 = max(_ids491, default=0)
    _mc491, _bad491 = objection_map_progress(_om491.read_text(encoding="utf-8") if _om491.exists() else "", _ids491)
    check(not _bad491, "Check 491: objection-map が実在する不利な事実の追随番号を一意に述べる",
          f"Check 491: objection-map の追随番号が確定しない: {_bad491}", blocking=True)
    if _mc491 is not None:
        check(
            _mc491 >= _top491,
            f"Check 491 (ADVISORY): objection-map は against.md の最新 #{_top491} まで追いついている",
            (f"Check 491 (ADVISORY): objection-map は #{_mc491} までで、against.md は #{_top491} まで在る。"
             "読んで反論を足すか、足すものが無いと判断したなら数を上げよ (この表は 2 度古くなった)"),
            blocking=False,
        )


def _self_test_objection_progress():
    """Run the real consumers with read-only in-memory progress fixtures."""
    import hashlib
    import importlib
    import json
    from types import SimpleNamespace
    from unittest.mock import patch

    cases = [
        ("current", "last caught up at #3", {1, 2, 3}, 3, True),
        ("old-real-id", "last caught up at #2", {1, 2, 3}, 2, True),
        ("future-id", "last caught up at #4", {1, 2, 3}, None, False),
        ("large-future-id", "last caught up at #99999", {1, 2, 3}, None, False),
        ("gap", "last caught up at #2", {1, 3}, None, False),
        ("same-again", "last caught up at #3; last caught up at #3", {1, 2, 3}, 3, True),
        ("conflict", "last caught up at #3; last caught up at #2", {1, 2, 3}, None, False),
        ("unknown-second", "last caught up at #3; last caught up at #99999", {1, 2, 3}, None, False),
        ("no-marker", "no progress record", {1, 2, 3}, None, False),
        ("no-number", "last caught up at", {1, 2, 3}, None, False),
        ("no-hash", "last caught up at 3", {1, 2, 3}, None, False),
        ("zero", "last caught up at #0", {1, 2, 3}, None, False),
        ("negative", "last caught up at #-1", {1, 2, 3}, None, False),
        ("leading-zero", "last caught up at #03", {1, 2, 3}, None, False),
        ("fraction", "last caught up at #3.1", {1, 2, 3}, None, False),
        ("suffix", "last caught up at #3a", {1, 2, 3}, None, False),
        ("unread", "last caught up at #unread", {1, 2, 3}, None, False),
        ("no-register", "last caught up at #3", set(), None, False),
        ("full-stop", "last caught up at #3. Next.", {1, 2, 3}, 3, True),
        ("parentheses", "(last caught up at #3)", {1, 2, 3}, 3, True),
        ("line-wrap", "last caught up at\n#3", {1, 2, 3}, 3, True),
        ("bad-second", "last caught up at #3; last caught up at #no", {1, 2, 3}, None, False),
    ]
    failures = []
    for label, text, ids, expected, valid in cases:
        value, problems = objection_map_progress(text, ids)
        if (value, not problems) != (expected, valid):
            failures.append(f"{label}: {(value, not problems)!r} != {(expected, valid)!r}")

    root = Path(__file__).resolve().parents[2]
    target = root / "LICENSES" / "ACD-1.0.objection-map.md"
    original = target.read_text(encoding="utf-8")
    digest = hashlib.sha256(target.read_bytes()).hexdigest()
    ids = {int(n) for n in re.findall(r"^\| (\d+) \|", against_text(root / "LICENSES"), re.M)}
    current, problems = objection_map_progress(original, ids)
    if problems or len(ids) < 2:
        raise AssertionError("current fixture needs a valid progress marker and at least two register IDs")
    latest = max(ids)
    stale = max(i for i in ids if i < latest)
    future = max(99999, latest + 1)
    source_marker = re.search(r"last caught up at #\d+", original)
    if not source_marker:
        raise AssertionError("repository fixture lacks the documented marker form")

    def replace(value):
        return original[:source_marker.start()] + f"last caught up at #{value}" + original[source_marker.end():]

    future_text = replace(future)
    if len(future_text.split()) != len(original.split()):
        raise AssertionError("the future-ID counterexample must preserve the word count")
    conflict_text = replace(latest).replace(
        f"last caught up at #{latest}", f"last caught up at #{latest}; last caught up at #{stale}", 1)
    repeated_text = original[:source_marker.end()] + "; " + source_marker.group(0) + original[source_marker.end():]
    absent_text = original[:source_marker.start()] + "progress not recorded" + original[source_marker.end():]
    actual_cases = [
        ("current", original, True, current >= latest, True, current >= latest),
        ("old-real-id", replace(stale), True, False, True, False),
        ("future-id", future_text, True, True, False, None),
        ("conflict", conflict_text, True, True, False, None),
        ("same-again", repeated_text, True, current >= latest, True, current >= latest),
        ("absent", absent_text, False, None, False, None),
    ]

    def legacy(text, _ids):
        match = re.search(r"last caught up at #(\d+)", text)
        return (int(match.group(1)), []) if match else (None, ["missing progress marker"])

    structure = importlib.import_module("checks_license_register_structure")
    self_reporting = importlib.import_module("checks_license_self_reporting")
    entry = importlib.import_module("checks_license_entry")
    read_text = Path.read_text
    read_cache = {}

    def invoke(module, text, helper):
        observations = []

        def observe(ok, good, bad, blocking=True, **_kwargs):
            label = good.split(":", 1)[0]
            if good.startswith("Check 491: objection-map"):
                label = "progress-valid"
            elif good.startswith("Check 491 (ADVISORY): objection-map"):
                label = "progress-current"
            observations.append((label, bool(ok), bool(blocking)))

        def fixture_read(path, *args, **kwargs):
            if path == target:
                return text
            # 覚えるのは repo の中の file だけ。Check の自己対照が書き直す一時の file を覚えると古い中身を読む
            #   (2026-12-03: main の Check 472p の添付の自己対照がここで落ちた)
            if root.resolve() not in Path(path).resolve().parents:
                return read_text(path, *args, **kwargs)
            key = (path, args, tuple(sorted(kwargs.items())))
            if key not in read_cache:
                read_cache[key] = read_text(path, *args, **kwargs)
            return read_cache[key]

        ctx = SimpleNamespace(ROOT=root, check=observe, errors=[], warnings=[])
        with patch.object(Path, "read_text", fixture_read), patch.object(structure, "objection_map_progress", helper):
            module.run(ctx)
        return observations, ctx.errors, ctx.warnings

    baseline, base_errors, base_warnings = invoke(structure, original, objection_map_progress)
    base_others = [x for x in baseline if not x[0].startswith("progress-")]
    if base_errors or any(not ok and blocking for _, ok, blocking in base_others):
        raise AssertionError("unmodified register checks must succeed")
    evidence = []
    for label, text, old_valid, old_current, new_valid, new_current in actual_cases:
        for mode, helper, valid, fresh in (
                ("legacy", legacy, old_valid, old_current),
                ("revised", objection_map_progress, new_valid, new_current)):
            observed, errors, warnings = invoke(structure, text, helper)
            validity = [ok for name, ok, blocking in observed if name == "progress-valid" and blocking]
            freshness = [ok for name, ok, blocking in observed if name == "progress-current" and not blocking]
            others = [x for x in observed if not x[0].startswith("progress-")]
            expected_freshness = [] if fresh is None else [fresh]
            if (validity != [valid] or freshness != expected_freshness or others != base_others
                    or errors != base_errors or warnings != base_warnings):
                failures.append(f"{label}/{mode}: {observed!r}; want valid={valid}, current={fresh}")
            evidence.append({"case": label, "mode": mode, "valid": validity, "current": freshness,
                             "other_register_checks_unchanged": others == base_others})

    # Check 460(k)'s reference rule and the entry's word-count/quotation checks
    # are actual consumers too. A five-digit future ID keeps every word count
    # unchanged and must not be mistaken for an already-blocked counterexample.
    other_observations = []
    # 入口の 472n の引用の照合 (load_sources と present) は 2 度の invoke で同じ答えを返す: load_sources は open() で読むので
    #   fixture_read (Path.read_text の差し替え) の外で、objection-map の中身に依らない。present は (引用, 同じ blob) の純関数。
    #   覚えて 2 度目を省く (2026-12-23・機械層: この自己検査は CI の 489 で最も重い行 (4 並列で 15 秒) で、entry の 2 回の
    #   run が半分を占め、その 6 割が引用の照合だった)。覚えた blob は loaded が持ち続けるので id は使い回されない
    import verify_dossier_quotations as vdq
    real_load, real_present, loaded, found = vdq.load_sources, vdq.present, {}, {}

    def load_once(root=".", cache=True):
        key = (str(root), cache)
        if key not in loaded:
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
    for module in (self_reporting, entry):
        with patch.object(vdq, "load_sources", load_once), patch.object(vdq, "present", present_once):
            before = invoke(module, original, objection_map_progress)
            after = invoke(module, future_text, objection_map_progress)
        for label, observed in (("current", before), ("future-id", after)):
            observations, errors, _warnings = observed
            if errors or not observations or any(not ok and blocking for _, ok, blocking in observations):
                failures.append(f"{module.__name__}/{label}: unexpected blocking failure {observations!r}")
            other_observations.append({"module": module.__name__, "case": label, "checks": observations})
        if before != after:
            failures.append(f"{module.__name__}: the future-ID fixture changed another check result")
    if hashlib.sha256(target.read_bytes()).hexdigest() != digest:
        failures.append("the source objection-map changed on disk")
    if failures:
        print("\n".join(failures))
        return 1
    print(json.dumps({"progress": evidence, "other_consumers": other_observations}, ensure_ascii=False, sort_keys=True))
    print(f"objection-progress self-test: {len(cases) + len(evidence) + len(other_observations)} passed")
    return 0


if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["--self-test-objection-progress"]:
        sys.exit(_self_test_objection_progress())
    if sys.argv[1:] in (["-h"], ["--help"]):
        print("checks_license_register_structure.py --self-test-objection-progress")
    else:
        sys.exit("usage: checks_license_register_structure.py --self-test-objection-progress")
