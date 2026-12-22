"""
checks_license_surfaces.py — ライセンスの提出物の Check 群 (445 / 451 / 452)
(2026-10-26 に checks_aio_config.py から切り出した — 980 行で Check 52 の advisory 950 を超え、
1,000 行の BLOCKING (Check 365) まで 20 行だった。OSI の作業で最も触る検査なので、止まる前に分けた)。

(444 ライセンス宣言の cross-surface coherence は 2026-11-08 に checks_license_declaration.py へ分けた —
938 行で Check 52 の advisory 900 を超えた。) 445 SPDX 提出用 XML の同期 / 451 機械可読記述子と条文 /
452 提出準備マーカー。いずれも自前で対象 file を読み、checks_aio_config.py の
他の Check (62-69) と変数を共有しない。
(453 凍結中の提出物と 490 確定した本文は 2026-12-23 に checks_license_freeze.py へ分けた —— 862 / 900 行で 12 月に
13 commit が入っていた。2 つは run の中の変数を他の Check と共有しない。)

Check inventory (Check 45 enforces sync with the `# ── N.` sections in run()):
  445. **SPDX 提出用 XML がライセンス本文と同期していること** (BLOCKING): SPDX License List への
       収録が受理されると提出者は **XML とテストテキストの作成**を求められる。その XML を手書きすると
       **本文を改善するたび silent に古くなる** —— しかも XML は普段誰も読まないので drift に
       気付く経路が無い (本リポジトリが繰り返し潰してきた「宣言はあるが実態が伴わない」class)。
       `LICENSES/ACD-1.0.txt` を単一ソースとして `generate_spdx_license_xml.py` が導出し、
       本 Check が「再生成して一致するか」を検証する (STATUS.md に対する Check 121 と同じ設計)。
       445a XML が本文から再生成した結果と byte 一致する / 445b XML が well-formed で
       licenseId が LICENSE の SPDX 識別子と一致する / 445c 本文の全条項番号が XML に現れる
       (段落分割で条項が落ちていない —— 提出テキストと配布テキストが食い違うと収録後に
       「テキストが一致しない」問題を起こす)。
  451. ACD-1.0 の機械可読記述子 (`LICENSES/ACD-1.0.machine.json`) が条文と整合すること。
       451d: 1.0 以外の版の記述子 (`ACD-<ver>.machine.json`) も、それぞれの版の本文と整合すること (2026-10-17)。
       451e: 1.3 より後の版の記述子は、gap を担う §6 / §8 / §9 をすべて引くこと (2026-11-01)。
       451f: 記述子の散文 (note など) が引く section と引用が、その版の本文に在ること (2026-11-08)。
       451g: 次版への生成で本文の再頒布の条件、確定日、説明の参照先を古い版のまま持ち越さないこと。
       ACD-1.0 §6.5 は「自動化されたシステムが判定できない許諾は、学習されるための著作物に
       とっては許諾ではない」と述べる。そう述べるライセンス自身が機械から判定できないのは
       自己矛盾なので、採用者がそのままコピーできる非 operative の記述子を置いている。
       ただし second source of truth は必ず drift するので 3 面を BLOCKING で縛る:
       451a = 記述子が引く clause 番号がすべて本文に実在する (記述子は要約ではなく**索引**
       なので、番号がずれた時点で「根拠を辿れる」という唯一の価値が消える)。
       451b = notice を通知例の全体と照合する（凍結 1.0/1.1 は Full text: より前の全段落も許す）。
       正常な通知・空白差と、先頭/末尾の欠落・識別子だけ・別版・型違いの対照を実行する。二重管理すると、片方だけ更新した
       瞬間に**採用者が古い通知を貼る**。451c = 公開 manifest の license boolean と食い違わ
       ない (判定する側はどちらか一方しか読まないので、食い違いは片方の読み手を確実に誤らせる
       —— C6 の「全公開面で食い違わない」の license 面)。3 部それぞれ単独で RED を実測済。
       (BLOCKING)

  452. 提出準備マーカー `LICENSES/READY-TO-SUBMIT.md` が実態と一致すること。マーカーは
       「ACD-1.0 がレビュー結果を見たいと思える水準に達した」という判断を **ファイルの存在**
       で表す成果物で、`ACD-1.0.submission.md` が「これが無い限り送るな」と参照している。
       **マーカーは腐ると最も危険な文書**である —— 条文を改訂したあと数値が古いままだと、
       読み手は「達した」という判断を **別のテキストについて** 読むことになる。存在するときだけ、
       主張する実測値 (節数 / 項数 / 行数) が本文と一致することと、**文中から導出した**参照先が
       すべて実在することを検証する。参照先をハードコード一覧の「文中に現れたら見る」形にすると、
       **参照を別の名前へ書き換えた瞬間に検査対象から外れる** (非 vacuity 検証で実測)。
       判断そのものを撤回するならファイルを削除するのが正しい。 (BLOCKING)

"""
import re
import sys
import json
import xml.etree.ElementTree as ET

from _lib_draft_markers import NOTICE_LEAD, TEXT_RULE_LEADS, clause_by_lead
from _lib_descriptor_json import loads_descriptor


def descriptor_notice_problem(source, notice, version):
    """記述子に複製した通知例の全体を照合する。採用者の通知形式を制限する検査ではない。"""
    number, body = clause_by_lead(source, NOTICE_LEAD)
    expected = " ".join(line.strip() for line in body.splitlines()
                        if line.strip() and len(line) - len(line.lstrip()) >= 11)
    expected = " ".join(expected.split())
    if not number or not expected:
        return "本文から通知例の全体を読み取れない"
    if not isinstance(notice, str):
        return f"notice は文字列でなければならない ({type(notice).__name__})"
    actual = " ".join(notice.split())
    allowed = {expected}
    if version in ("1.0", "1.1") and " Full text:" in expected:
        # この 2 版は凍結済みで、通知例の末尾 2 行を元から載せていない。その段落全体だけを例外とする。
        allowed.add(expected.split(" Full text:", 1)[0])
    if actual not in allowed:
        return f"notice が §{number} の通知例全体と一致しない: 記述子={actual[:70]!r} / 本文={expected[:70]!r}"
    return ""


def descriptor_notice_failures(root):
    """完全な通知と空白差は通し、欠落・別版・型違いを通さない対照 (451b)。"""
    failures = []
    for path in sorted((root / "LICENSES").glob("ACD-*.machine.json")):
        version = path.name[len("ACD-"):-len(".machine.json")]
        source = path.with_name(path.name.replace(".machine.json", ".txt"))
        if not source.exists():
            continue  # 本文の欠落自体は 451a/d が検出する。
        try:
            notice = json.loads(path.read_text(encoding="utf-8"))["notice"]
        except (ValueError, KeyError, TypeError):
            continue  # 実データは 451b/d が検出する。
        if not isinstance(notice, str):
            continue
        text = source.read_text(encoding="utf-8")
        cases = [("全体", notice, True), ("空白差", "\n  ".join(notice.split()), True),
                 ("識別子だけ", path.name[:-len(".machine.json")], False),
                 ("末尾の欠落", notice.rsplit(" ", 1)[0], False),
                 ("先頭の欠落", notice.split(" ", 1)[-1], False),
                 ("別版", notice.replace("ACD-", "ACD-999.", 1), False),
                 ("null", None, False), ("配列", [notice], False)]
        for label, candidate, valid in cases:
            if (not descriptor_notice_problem(text, candidate, version)) != valid:
                failures.append(f"{path.name}: {label}")
    if not list((root / "LICENSES").glob("ACD-*.machine.json")):
        failures.append("通知の対照を作る記述子が無い")
    if not descriptor_notice_problem("", "ACD-1.4", "1.4"):
        failures.append("本文の通知例が無い")
    return failures


def descriptor_generation_failures(root):
    """451g の生成回帰。両 schema と前版承認済みの対照を読み、凍結ファイルには書かない。

    記述子の生成は prepare_version_freeze.descriptor (L の前版の記述子を読む)。一時の LICENSES へ差し替えて呼ぶ。
    """
    import json
    import tempfile
    from pathlib import Path
    from unittest.mock import patch
    import prepare_version_freeze as freeze

    licenses = root / "LICENSES"
    text_path = licenses / "ACD-1.5.txt"
    if not text_path.exists():
        text_path = licenses / "ACD-1.5-DRAFT.txt"
    body = text_path.read_text(encoding="utf-8").split("-" * 80, 1)[1]
    date = "2099-12-31"  # 入力日の一致を調べる対照値。確定や書き込みはしない。
    bad = []
    with tempfile.TemporaryDirectory() as scratch:
        fixture = Path(scratch)
        for prev in ("1.3", "1.4"):
            source = json.loads((licenses / f"ACD-{prev}.machine.json").read_text(encoding="utf-8"))
            if prev == "1.4":
                source["statusAtFixing"].update(osiApproved=True, spdxListed=True, legalReview=True)
            (fixture / f"ACD-{prev}.machine.json").write_text(json.dumps(source), encoding="utf-8")
            try:
                with patch.object(freeze, "L", fixture):
                    generated = json.loads(freeze.descriptor("1.5", prev, body, date))
            except (KeyError, ValueError, SystemExit) as exc:
                bad.append(f"{prev} → 1.5: 生成できない ({exc})")
                continue
            status = generated.get("statusAtFixing", {})
            if (generated.get("schemaVersion") != 2 or status.get("date") != date
                    or any(status.get(k) is not False for k in ("osiApproved", "spdxListed", "legalReview"))):
                bad.append(f"{prev} → 1.5: 新版の確定日・状態が前版から独立していない")
            comment = generated.get("$comment", "")
            if ("LICENSES/ACD-1.5.txt" not in comment or "ACD-1.4" in comment or "ACD-1.3" in comment
                    or "section 15.4" in comment or "section 6.5" in comment):
                bad.append(f"{prev} → 1.5: 説明が 1.5 本文を指さないか、前版の条 (§15.4・旧 §6.5) を引く")
            note = generated.get("reservationsAndLimits", {}).get("textRedistribution", {}).get("note", "")
            if "Differences of line breaking, indentation, or markup are not modifications" not in note:
                bad.append(f"{prev} → 1.5: 再頒布注が 1.5 §10.5 の改行・字下げ・markup の例外を落としている")
    return bad


def run(ctx):
    ROOT = ctx.ROOT
    check = ctx.check
    read = ctx.read
    extract = ctx.extract
    warnings = ctx.warnings

    # ── 445. SPDX 提出用 XML がライセンス本文と同期していること (BLOCKING) ─────────────
    # 提出物を手書きすると本文の改善に追従せず silent に古くなる。単一ソース (ACD-1.0.txt) から
    # 導出し、ここで「再生成して一致するか」を検証する (Check 121 と同じ regenerate-compare)。
    import subprocess as _sp445
    import xml.etree.ElementTree as _ET445
    _xml445 = ROOT / "LICENSES" / "ACD-1.0.spdx.xml"
    # **全版の XML を照合する (2026-11-01)**: 生成器は `--version` で任意の版の XML を作れるようになった。
    # 出す版の XML を置いた日から、その版も同じ 445a〜e で守る (決め打ちだと、置いた XML が無検査になる)。
    # 1.0 の XML は凍結された提出物 (Check 453) なので、存在必須は 1.0 だけ。
    _xmls445 = sorted((ROOT / "LICENSES").glob("ACD-*.spdx.xml"))
    _gen445 = ROOT / ".github" / "scripts" / "generate_spdx_license_xml.py"
    if not (_xml445.exists() and _gen445.exists()):
        check(False, "", f"Check 445: SPDX 提出物または生成器が無い "
                         f"(xml={_xml445.exists()} / generator={_gen445.exists()})", blocking=True)
    else:
        from generate_spdx_license_xml import source_boundary_failures
        _boundaries445 = source_boundary_failures()
        for _xml445 in _xmls445:
            _ver445 = _xml445.name[len("ACD-"):-len(".spdx.xml")]
            # 445a — 再生成して一致するか
            _r445 = _sp445.run([sys.executable, str(_gen445), "--check", "--version", _ver445],
                               cwd=str(ROOT), capture_output=True, text=True)
            check(
                _r445.returncode == 0 and not _boundaries445,
                f"Check 445a: SPDX 提出用 XML (ACD-{_ver445}) が本文と同期している",
                (f"Check 445a: SPDX 提出用 XML が本文と同期していない — 比較する版と生成器を確認せよ。"
                 f"凍結済みの XML を再生成して差分を上書きしない。単一ソースは LICENSES/ACD-{_ver445}.txt。"
                 f"詳細: {_r445.stdout.strip() or _r445.stderr.strip()} / 本文境界の対照: {_boundaries445}"),
                blocking=True,
            )

            # 445b — well-formed かつ識別子が**出典の本文 (ACD-1.0.txt) の版**と一致
            #   2026-10-25 までは LICENSE の識別子と照合していたが、適用する版を 1.3 へ切り替えた日に
            #   「1.0 の提出物が 1.0 を名乗っている」正しい状態を誤検出した。XML は凍結された 1.0 の提出物で、
            #   照合すべきは**それが導出された本文**である。
            _bad445 = []
            try:
                _root445 = _ET445.fromstring(_xml445.read_text(encoding="utf-8"))
                _lic445 = _root445.find("{http://www.spdx.org/license}license")
                if _lic445 is None:
                    _bad445.append("license 要素が無い")
                else:
                    _src_id445 = re.sub(r"\.spdx\.xml$", "", _xml445.name)
                    if _lic445.get("licenseId") != _src_id445:
                        _bad445.append(f"licenseId {_lic445.get('licenseId')!r} != 出典の版 {_src_id445!r}")
            except Exception as _e445:
                _bad445.append(f"XML が well-formed でない: {_e445}")
            check(
                not _bad445,
                "Check 445b: SPDX 提出用 XML が well-formed で識別子が出典の版と一致",
                f"Check 445b: SPDX 提出物の構造/識別子に問題がある: {_bad445}",
                blocking=True,
            )

            # 445c — 本文の全条項が XML に現れる (段落分割で落ちていない)
            _src445 = (ROOT / "LICENSES" / f"ACD-{_ver445}.txt").read_text(encoding="utf-8")
            _clauses445 = re.findall(r"^  (\d+\.\d+)\s", _src445, re.M)
            try:
                _joined445 = " ".join(
                    (_p.text or "") for _p in
                    _ET445.fromstring(_xml445.read_text(encoding="utf-8"))
                    .findall(".//{http://www.spdx.org/license}p"))
            except Exception:
                _joined445 = ""
            _miss445 = [_c for _c in _clauses445 if _c not in _joined445]
            check(
                _clauses445 and not _miss445,
                f"Check 445c: 本文の全 {len(_clauses445)} 条項が SPDX 提出用 XML に現れる",
                (f"Check 445c: SPDX 提出用 XML に現れない条項がある: {_miss445[:8]}。"
                 "**提出テキストと配布テキストが食い違うと、収録後に「テキストが一致しない」問題を起こす**。"
                 "生成器の段落分割ロジックを見直せ"),
                blocking=True,
            )

            # 445d — 段落の先頭に立つ条項番号が、本文の条項列と **順序・個数まで一致**する。
            # [ADD 2026-08-23] 445c は「条項が *現れる*」しか見ないので、**1 つの文が 2 つの段落に
            #   割れても素通り**する (割れた後半が実在の条項番号で始まると 445b/c のどちらにも掛から
            #   ない)。実際に生成器が折り返しの継続行を新段落と誤認し、§16.5 の「…and Section」/
            #   「10.5 applies.」など **3 文が割れていた**。Check 445a の regenerate-compare も、
            #   生成器自体が壊れていれば**壊れた出力どうしが一致する**ので捕捉できない。
            #   本文の条項列 (indent 2 の `N.N `) と、XML で段落頭に立つ条項番号の列を突き合わせる。
            try:
                _ps445 = [(_p.text or "").strip() for _p in
                          _ET445.fromstring(_xml445.read_text(encoding="utf-8"))
                          .findall(".//{http://www.spdx.org/license}p")]
            except Exception:
                _ps445 = []
            _xmlseq445 = [_t.split()[0] for _t in _ps445 if re.match(r"^\d+\.\d+\s", _t)]
            _seq_ok445 = bool(_clauses445) and _xmlseq445 == _clauses445
            _extra445 = [_c for _c in _xmlseq445 if _xmlseq445.count(_c) > _clauses445.count(_c)]
            check(
                _seq_ok445,
                f"Check 445d: XML の段落頭に立つ条項番号 {len(_xmlseq445)} 件が本文の条項列と順序・個数まで一致",
                (f"Check 445d: 段落分割が本文の条項構造と食い違っている "
                 f"(本文 {len(_clauses445)} 件 / XML {len(_xmlseq445)} 件"
                 + (f"・重複 {sorted(set(_extra445))[:5]}" if _extra445 else "") + ")。"
                 "**折り返しの継続行を新段落と誤認すると 1 つの文が 2 つに割れる** —— 割れた後半が"
                 "実在の条項番号で始まると 445b/445c のどちらにも掛からず、445a の regenerate-compare も"
                 "生成器が壊れていれば壊れた出力どうしで一致してしまう。"
                 "`generate_spdx_license_xml.py` の段落判定を**インデント込み**で行え"),
                blocking=True,
            )

            # 445e — standardLicenseHeader が §16.1 の通知文から導出されている。
            # [ADD 2026-08-23] SPDX ツールはこの要素で **ソースファイルに書かれた通知**を照合する。
            #   §16.2 は「識別子・SPDX タグ・名称による参照で十分な通知になる」と述べているので、
            #   header が欠けると **識別子タグは拾えても散文の通知が拾えない** —— 宣言が届かない。
            #   §16.1 の通知文の実体 (SPDX 識別子行 / 全文への導線 / 名称と版数) が header に
            #   現れることを検証する。可変部 (`<location of this file>`) は `<alt>` で表すのが
            #   SPDX の作法で、§16.4 (本文を改変して同名配布しない) とは衝突しない ——
            #   **header は Work に添える通知であって Dedication の本文ではない** (§16.5)。
            _hdr445 = ""
            try:
                _h = _ET445.fromstring(_xml445.read_text(encoding="utf-8")).find(
                    ".//{http://www.spdx.org/license}standardLicenseHeader")
                if _h is not None:
                    _hdr445 = " ".join("".join(_e.itertext()) for _e in
                                       _h.findall("{http://www.spdx.org/license}p"))
            except Exception:
                _hdr445 = ""
            # [FIX 2026-08-24] 期待値を **§16.1 から導出**する。従来は 3 つのマーカーを
            #   リテラルで持っており、§16.1 に行を足しても検査対象にならなかった ——
            #   実際、生成器の側もハードコードした接頭辞リストで絞っていたため、追加した
            #   「Machine learning … a patent licence is granted.」が **header から silent に
            #   落ちたのに 445e は緑のまま**だった。通知ブロックは条項本文より深く
            #   インデントされている (条項継続 = 7 / 通知 = 11) ので、そこから導ける。
            _need445e = []
            try:
                _blk445 = clause_by_lead(_src445, NOTICE_LEAD)[1]
                _need445e = [_l.strip() for _l in _blk445.splitlines()
                             if _l.strip() and (len(_l) - len(_l.lstrip())) >= 11]
            except ValueError:
                _need445e = []
            # header は 79 桁の折り返しを畳むので、比較も空白を潰した上で部分一致で見る。
            _flat445 = " ".join(_hdr445.split())
            _missh445 = [_n for _n in _need445e
                         if " ".join(_n.split()) not in _flat445
                         and not _n.startswith("Full text:")]   # 可変部は <alt> になる
            _has_alt445 = "<alt " in _xml445.read_text(encoding="utf-8")
            check(
                _hdr445 and _need445e and not _missh445 and _has_alt445,
                f"Check 445e: standardLicenseHeader が §16.1 の通知文 {len(_need445e)} 行を"
                "すべて担っている",
                (f"Check 445e: standardLicenseHeader が欠落/不完全 (欠け: {_missh445}"
                 + ("" if _has_alt445 else " / 可変部の <alt> が無い") + ")。"
                 "**SPDX ツールはこの要素でソースファイル中の通知を照合する** —— 欠けると "
                 "SPDX-License-Identifier タグは拾えても、§16.1 が定める散文の通知は認識されない。"
                 "`generate_spdx_license_xml.py` の `_standard_header()` は §16.1 から導出するので、"
                 "本文側の通知文を変えたら再生成せよ"),
                blocking=True,
            )

    # ── 451. ACD-1.0 の機械可読記述子が条文と整合すること (BLOCKING) ─────────────────
    # ACD-1.0 §6.5 は「**自動化されたシステムが判定できない許諾は、学習されるための著作物に
    # とっては許諾ではない**」と述べる。そう述べるライセンス自身が機械から判定できないのは
    # 自己矛盾なので、`LICENSES/ACD-1.0.machine.json` を置いている (非 operative・採用者が
    # そのままコピーできる形)。ただし**second source of truth は必ず drift する**ので、
    # 3 面を BLOCKING で縛る:
    #   451a: 記述子が引く clause 番号がすべて本文に実在する (引用先の捏造/番号ずれを防ぐ)
    #   451b: 記述子の notice が §16.1 の通知文と一致する (通知の二重管理を防ぐ)
    #   451g: 次版の記述子の再頒布注・確定日・説明の参照先を生成前に検証する
    #   451c: 公開 manifest の license ブロックと boolean が食い違わない
    #         (`ai_training_permitted` / `tdm_reservation` / `attribution_required`)
    _md451 = ROOT / "LICENSES" / "ACD-1.0.machine.json"
    _lic451 = ROOT / "LICENSES" / "ACD-1.0.txt"
    if _md451.exists() and _lic451.exists():
        import json as _json451
        _src451 = _lic451.read_text(encoding="utf-8")
        _nums451 = set(re.findall(r"^  (\d+\.\d+)\s", _src451, re.M))
        try:
            _d451 = loads_descriptor(_md451.read_text(encoding="utf-8"))
        except ValueError as _e451:
            _d451 = None
            check(False, "", f"Check 451: ACD-1.0.machine.json を一意に読めない: {_e451}",
                  blocking=True)
        if _d451 is not None:
            _cited451 = []

            def _walk451(o):
                if isinstance(o, dict):
                    if "clause" in o and isinstance(o["clause"], str):
                        _cited451.append(o["clause"])
                    for _v in o.values():
                        _walk451(_v)
                elif isinstance(o, list):
                    for _v in o:
                        _walk451(_v)

            _walk451(_d451)
            _bad451 = sorted({_c for _c in _cited451 if _c not in _nums451})
            check(
                bool(_cited451) and not _bad451,
                f"Check 451a: 機械可読記述子が引く {len(_cited451)} 件の clause がすべて本文に実在",
                (f"Check 451a: ACD-1.0.machine.json が実在しない条項を引いている: {_bad451}。"
                 "**記述子は条文の要約ではなく索引**なので、番号がずれた時点で「根拠を辿れる」"
                 "という唯一の価値が消える。条項を再採番したら記述子も同一 commit で追従させよ"),
                blocking=True,
            )
            # 451b — 記述子に複製した通知例全体を照合する。部分文字列では識別子だけでも通った。
            _notice451 = descriptor_notice_problem(_src451, _d451.get("notice"), "1.0")
            _notice_probes451 = descriptor_notice_failures(ROOT)
            check(
                not _notice451 and not _notice_probes451,
                "Check 451b: 記述子の notice が通知例と一致 (凍結 1.0/1.1 の既存短縮形のみ許す・欠落と型違いの対照も検証)",
                (f"Check 451b: {_notice451}; 対照={_notice_probes451}。"
                 "通知文を二重管理すると、片方だけ更新した瞬間に**採用者が古い通知を貼る**"),
                blocking=True,
            )
            # 451c — 公開 manifest の license boolean と食い違わない
            _man451 = ROOT / ".well-known" / "aio-manifest.json"
            _pairs451 = [
                ("ai_training_permitted", ("permissions", "machineLearningTraining"), True),
                ("tdm_reservation", ("reservationsAndLimits", "tdmReservation"), False),
                ("attribution_required", ("requirements", "attribution"), False),
            ]
            _mis451 = []
            if _man451.exists():
                try:
                    _lic_blk451 = _json451.loads(_man451.read_text(encoding="utf-8")).get("license", {})
                except ValueError:
                    _lic_blk451 = {}
                for _mk451, _path451, _ in _pairs451:
                    _mv451 = _lic_blk451.get(_mk451)
                    _dv451 = (_d451.get(_path451[0], {}) or {}).get(_path451[1], {}).get("value")
                    # 欠落も不一致として扱い、JSON boolean 同士を比較する (2026-11-08 の欠落検査を維持)。
                    # Python では 0 == False / 1 == True なので数値型は別に拒否する。
                    if type(_mv451) is not bool or type(_dv451) is not bool or _mv451 is not _dv451:
                        _mis451.append(f"{_mk451}: manifest={_mv451} / 記述子={_dv451}")
                # 登録状態 (記述子では top-level の真偽値)。manifest がそれを名乗るなら一致させる
                # (2026-09-24: manifest の license ブロックだけが未登録であることを言っていなかった)
                for _mk451, _dk451 in (("spdx_listed", "spdxListed"), ("osi_approved", "osiApproved")):
                    _mv451 = _lic_blk451.get(_mk451)
                    _dv451 = _d451.get(_dk451)
                    if _mv451 is None:
                        _mis451.append(f"{_mk451}: manifest に無い (記述子={_dv451}) —— 未登録の識別子を"
                                       "spdx_id として名乗る面が、登録状態を言わない")
                    elif type(_mv451) is not bool or type(_dv451) is not bool or _mv451 is not _dv451:
                        _mis451.append(f"{_mk451}: manifest={_mv451} / 記述子={_dv451}")
            check(
                not _mis451,
                "Check 451c: 記述子と公開 manifest の license boolean が一致",
                (f"Check 451c: 機械可読な license の主張が面ごとに食い違っている: {_mis451}。"
                 "**判定する側はどちらか一方しか読まない**ので、食い違いは片方の読み手を"
                 "確実に誤らせる (C6 の『全公開面で食い違わない』の license 面)"),
                blocking=True,
            )
    else:
        check(False, "Check 451: ACD-1.0.machine.json と本文が存在",
              "Check 451: LICENSES/ACD-1.0.machine.json もしくは ACD-1.0.txt が無い",
              blocking=True)

    # 451d — 1.0 以外の版の記述子も、その版の本文と照合する (2026-10-17)
    #   `ACD-1.1.machine.json` の `$comment` は「各事実が引く条項が本文に実在することを BLOCKING の
    #   CI 検査が確かめる」と自分で述べていたが、**451a〜c は 1.0 しか見ていなかった** ——
    #   凍結された記述子が、自分を守っていない検査を名指ししていた。1.1 は凍結中で直せないので、
    #   **記述子の側ではなく検査の側を、その主張が真になるように広げる**。版を確定するたびに
    #   記述子が 1 つ増えるので、対象は glob で導出する（決め打ちにすると次の版で黙って外れる）。
    #   照合するのは 451a / 451b と同じ 2 面 + `text` が自分の版の本文を指すこと。
    _bad451d = []
    _seen451d = []
    _tgt451e = []
    for _md in sorted((ROOT / "LICENSES").glob("ACD-*.machine.json")):
        _ver = _md.name[len("ACD-"):-len(".machine.json")]
        if _ver == "1.0":
            continue
        _seen451d.append(_ver)
        _txt = ROOT / "LICENSES" / f"ACD-{_ver}.txt"
        if not _txt.exists():
            _bad451d.append(f"{_md.name}: 対応する本文 ACD-{_ver}.txt が無い")
            continue
        _src = _txt.read_text(encoding="utf-8")
        _nums = set(re.findall(r"^  (\d+\.\d+)\s", _src, re.M))
        try:
            _d = loads_descriptor(_md.read_text(encoding="utf-8"))
        except ValueError as _e:
            _bad451d.append(f"{_md.name}: 記述子 JSON を一意に読めない ({_e})")
            continue
        _cited = []

        def _walk451d(o):
            if isinstance(o, dict):
                if "clause" in o and isinstance(o["clause"], str):
                    _cited.append(o["clause"])
                for _v in o.values():
                    _walk451d(_v)
            elif isinstance(o, list):
                for _v in o:
                    _walk451d(_v)

        _walk451d(_d)
        _miss = sorted({_c for _c in _cited if _c not in _nums})
        if not _cited:
            _bad451d.append(f"{_md.name}: clause を 1 件も引いていない")
        if _miss:
            _bad451d.append(f"{_md.name}: 本文に無い条項を引いている {_miss}")
        _notice = descriptor_notice_problem(_src, _d.get("notice"), _ver)
        if _notice:
            _bad451d.append(f"{_md.name}: {_notice}")
        if not str(_d.get("text", "")).endswith(f"/LICENSES/ACD-{_ver}.txt"):
            _bad451d.append(f"{_md.name}: text が自分の版の本文を指していない ({_d.get('text')!r})")
        if str(_d.get("version", "")) != _ver or str(_d.get("spdxId", "")) != f"ACD-{_ver}":
            _bad451d.append(f"{_md.name}: version/spdxId が file 名の版 {_ver} と一致しない")
        # 451e (2026-11-01・portfolio-bb の提案 / against.md #269(b)): PREAMBLE が名乗る gap は
        #   機械学習・特許・機械生成の 3 つで、条文では §6 / §8 / §9 が担う (468d と同じ対応)。
        #   1.1〜1.3 の記述子は §9 を指すキーを 1 つも持たず、**記述子だけを読む消費者には 3 つ目の
        #   gap が存在しない**。凍結で直せないので、1.3 より後の版の記述子から要求する
        #   (記述子は版の確定で作られるので、次の確定の日に効く)。
        try:
            _vt451e = tuple(int(_x) for _x in _ver.split("."))
        except ValueError:
            _vt451e = (0,)
        if _vt451e > (1, 3):
            _tgt451e.append(_ver)
            _secs451e = {_c.split(".", 1)[0] for _c in _cited}
            # 書き直した版 (通知の条が §10.1・2026-11-24 の議題 15) では、3 つの gap を §2 (許諾) と §3 (Reservation と機械生成) が担う
            _gap451e = {"2", "3"} if clause_by_lead(_src, NOTICE_LEAD)[0] == "10.1" else {"6", "8", "9"}
            _lack451e = sorted(_gap451e - _secs451e, key=int)
            if _lack451e:
                _bad451d.append(f"451e: {_md.name} が gap を担う §{'/§'.join(_lack451e)} を 1 つも引いていない "
                                "(PREAMBLE の 3 つの gap が記述子から見えない)")
        # 451f (2026-11-08・portfolio-aa の問い): 451a〜e は `clause` と notice と boolean しか見ず、note などの
        #   散文を読んでいなかった。散文が引く section の番号と "…" の引用は、自分の版の本文に在ること。
        #   散文が本文より広い約束を述べていないかは機械に見えないので、確定の日に人が読む。
        _norm451f = " ".join(_src.split())
        _secs451f = {_c.split(".", 1)[0] for _c in _nums}
        _strs451f = []

        def _walk451f(o, k=""):
            if isinstance(o, dict):
                for _k, _v in o.items():
                    _walk451f(_v, _k)
            elif isinstance(o, list):
                for _v in o:
                    _walk451f(_v, k)
            elif isinstance(o, str) and k not in ("$comment", "notice", "clause", "text"):
                _strs451f.append(o)

        _walk451f(_d)
        for _s in _strs451f:
            for _r in re.finditer(r"\b[Ss]ections?\s+(\d+(?:\.\d+)?(?:(?:,\s*|\s+and\s+|\s+or\s+|\s+to\s+)\d+(?:\.\d+)?)*)", _s):
                for _c in re.findall(r"\d+(?:\.\d+)?", _r.group(1)):
                    if _c not in (_nums if "." in _c else _secs451f):
                        _bad451d.append(f"451f: {_md.name} の散文が ACD-{_ver}.txt に無い section {_c} を引く")
            for _q in re.findall(r'"([^"]{6,})"', _s):
                if " ".join(_q.split()) not in _norm451f:
                    _bad451d.append(f"451f: {_md.name} の散文の引用 {_q[:40]!r} が ACD-{_ver}.txt に無い")
    check(
        bool(_seen451d) and not _bad451d,
        (f"Check 451d: 1.0 以外の版の記述子 {_seen451d} がそれぞれの本文と整合 "
         f"(451e の対象 = 1.3 より後の記述子: {_tgt451e or 'まだ無い —— 版の確定時に作られ、その日から効く'})"),
        (f"Check 451d: 版ごとの記述子が本文と食い違う: {_bad451d or '1.0 以外の記述子が 1 つも無い'}。"
         "**記述子は自分の版の条文の索引**であり、凍結された記述子は自分を守る検査を名指ししている"),
        blocking=True,
    )

    # 451g: 確定の道具が次版の記述子に書く textRedistribution の注が、草案の §16.4 の鍵の語を落とさないこと (2026-11-16・9b)。
    #   errata E10 は「記述子が唯一の制限を記述していない」で、1.1〜1.3 の記述子は閉じたが、1.4 の注は道具に書き込まれた文で
    #   作られる。草案の §16.4 が動いたのに注が「ACD- で始まる」のまま残り、確定すると記述子が本文と違うことを言う形だった
    import prepare_version_freeze as _pvf451g
    _d451g = _pvf451g.working_draft()
    _n451g, _b451g = clause_by_lead(_d451g.read_text(encoding="utf-8"), TEXT_RULE_LEADS) if _d451g else (None, "")
    _c451g = " ".join(_b451g.split())
    _vs451g = [(_t,) if isinstance(_t, str) else _t for _t in _pvf451g.TEXT_REDISTRIBUTION_TERMS]
    _miss451g = [_v[0] for _v in _vs451g if any(_w in _c451g for _w in _v)
                 and not any(_w in _pvf451g.TEXT_REDISTRIBUTION_NOTE for _w in _v)]
    #   鍵の組が草案にどれも当たらなければ、照らしが空になったとして RED (2026-12-21・#10099: 草案の言い換えで黙った)
    _miss451g += [f"草案に無い鍵: {_t[0]}" for _t in _pvf451g.TEXT_REDISTRIBUTION_REQUIRED if not any(_w in _c451g for _w in _t)]
    _generation451g = descriptor_generation_failures(ROOT)
    check(bool(_c451g) and not _miss451g and not _generation451g,
          f"Check 451g: 記述子の再頒布注が草案 ({_d451g.name if _d451g else '?'}) の §{_n451g} と合い、生成時の確定日・説明が新版を指す",
          (f"Check 451g: 再頒布注の不足語 {_miss451g} (草案の §{_n451g} の読取={bool(_c451g)})、"
           f"生成の不整合 {_generation451g}。prepare_version_freeze.descriptor と次版の本文を照合する (errata E10 の型)"),
          blocking=True)

    # ── 452. 提出準備マーカーが実態と一致すること (BLOCKING) ─────────────────────────
    # `LICENSES/READY-TO-SUBMIT.md` は「レビュー結果を見たいと思える水準に達した」という判断を
    # **ファイルの存在**で表すマーカーで、`ACD-1.0.submission.md` が「これが無い限り送るな」と
    # 参照している。**マーカーは腐ると最も危険な文書**である —— 条文を改訂したあと数値が古い
    # ままだと、読み手は「達した」という判断を **別のテキストについて**読むことになる。
    # 存在するときだけ、主張する実測値 (節数 / 項数 / 行数) と参照ファイルの実在を検証する。
    _rts452 = ROOT / "LICENSES" / "READY-TO-SUBMIT.md"
    _lic452 = ROOT / "LICENSES" / "ACD-1.0.txt"
    if _rts452.exists() and _lic452.exists():
        _src452 = _lic452.read_text(encoding="utf-8")
        _txt452 = _rts452.read_text(encoding="utf-8")
        _real452 = {
            "節": len(re.findall(r"^\d+\. [A-Z]", _src452, re.M)),
            "項": len(re.findall(r"^  \d+\.\d+\s", _src452, re.M)),
            "行": len(_src452.splitlines()),
        }
        _claim452 = re.search(r"(\d+) 節 / (\d+) 項 / (\d+) 行", _txt452)
        _bad452 = []
        if not _claim452:
            _bad452.append("実測値の記載 (`N 節 / N 項 / N 行`) が見つからない")
        else:
            for _k452, _v452 in zip(("節", "項", "行"), _claim452.groups()):
                if int(_v452) != _real452[_k452]:
                    _bad452.append(f"{_k452}: 記載={_v452} / 実測={_real452[_k452]}")
        # 参照先は**文中から導出**する。ハードコードした一覧を「文中に現れたら見る」形にすると、
        # **参照を別の名前へ書き換えた瞬間に検査対象から外れる** (2026-08-24 の非 vacuity 検証で
        # 実測: `ACD-1.0.spdx.xml` を存在しない名前へ替えても緑のままだった)。
        for _ref452 in sorted(set(re.findall(
                r"(?:LICENSES|docs|\.github)/[\w./-]+\.(?:txt|md|xml|json|py)", _txt452))):
            if not (ROOT / _ref452).exists():
                _bad452.append(f"参照先が無い: {_ref452}")
        # 接頭辞の無い名前も見る (2026-11-12・監査 #177): 本文の inline 参照の大半は `ACD-OSI-BOTTLENECKS.md` の
        #   ような接頭辞なしの名前で、旧版は存在しない名前へ替えても通した。LICENSES/ からの相対・ドシエの略称
        #   (`against.md` = `ACD-1.0.against.md`)・リポジトリの根・docs/architecture/ の順に解決し、どれでもなければ RED
        _n452 = 0
        for _ref452 in sorted(set(re.findall(r"(?<![\w/.-])([\w.-]+(?:/[\w.-]+)*\.(?:txt|md|xml|json|py|yml|html))(?![\w/-])",
                                             _txt452)) - set(re.findall(r"(?:LICENSES|docs|\.github)/[\w./-]+", _txt452))):
            if re.match(r"(?:LICENSES|docs|\.github)/", _ref452):
                continue
            _n452 += 1
            if not any(_c.exists() for _c in (ROOT / "LICENSES" / _ref452, ROOT / "LICENSES" / f"ACD-1.0.{_ref452}",
                                              ROOT / _ref452, ROOT / "docs" / "architecture" / _ref452)):
                _bad452.append(f"参照先が無い (接頭辞なし): {_ref452}")
        check(
            not _bad452,
            f"Check 452: 提出準備マーカーが実態と一致 ({_real452['節']} 節 / "
            f"{_real452['項']} 項 / {_real452['行']} 行・接頭辞なしの参照 {_n452} 件も実在)",
            (f"Check 452: READY-TO-SUBMIT.md が実態とずれている: {_bad452}。"
             "**マーカーは腐ると最も危険な文書** —— 条文を改訂したあと数値が古いままだと、"
             "読み手は「レビュー結果を見たい水準に達した」という判断を **別のテキストについて** "
             "読むことになる。条文を触ったら同一 commit で数値も更新せよ "
             "(判断そのものを撤回するなら、ファイルを削除するのが正しい)"),
            blocking=True,
        )
    else:
        # 対象が無いのに黙って skip しない (2026-11-02): 改名・移動を正しく済ませると他の Check は全部緑のまま、
        # ここだけが OK も ERROR も出さずに消える (460 / 469 で踏んだ形)。
        check(False, "Check 452: 対象ファイル",
              f"Check 452: 検査対象 {_rts452.relative_to(ROOT).as_posix()} / {_lic452.relative_to(ROOT).as_posix()} が無い —— 改名・移動したならこの Check の参照先を直す (黙って skip しない)")
