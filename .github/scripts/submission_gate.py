#!/usr/bin/env python3
"""submission_gate.py — 凍結済みの版を license-review へ出す日に、段 6b と 6c を機械で確かめる。

**なぜ在るか (2026-11-23・6d の指摘・fc)**: 段 6b (出す版を license-discuss に少なくとも 30 日置く) の止めは、
`prepare_version_freeze.py` の gate_6b だけが持ち、それは「確定するとき」に草案の冒頭の "Changes since the version posted
on <日付>" を読む。1.4 は list に出す前に `--not-for-submission` で確定したので、1.4 そのものを出す日には確定の道具が
回らず、6b を見る機械が 1 つも無かった (REVISION-PROTOCOL §3.6 の 6b の行は「手で確かめる」と書いていた)。この道具は、
凍結済みの版について、投稿の記録 (FROZEN.md の POSTED-VERSION marker) から 30 日を数え、6c (未読 0・反映) と写しの鮮度を
gate_6c で見る。止まれば理由を出して非 0 で終わる。何も書き換えない。

投稿の記録 (オーナーの投稿が公開アーカイブに届いたのを確かめた人が FROZEN.md に足す。送信控えでなくアーカイブの URL):
    <!-- POSTED-VERSION: ACD-1.4 2026-12-01 https://lists.opensource.org/pipermail/license-discuss_lists.opensource.org/2026-December/123456.html -->
拒否された投稿 (届いていない) の道:
    <!-- POSTING-REJECTED: ACD-1.4 2026-12-01 LICENSES/rounds/<stub>.txt -->  と、その日より後の
    <!-- STAGE-6B-DECISION: <日付> proceed <理由> -->  (gate_6b の拒否の道と同じ形)

使い方:
    python3 .github/scripts/submission_gate.py ACD-1.4
"""
from __future__ import annotations

import datetime
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
L = ROOT / "LICENSES"
URL = re.compile(r"https://lists\.opensource\.org/pipermail/license-discuss_lists\.opensource\.org/(\d{4}-[A-Z][a-z]+)/\d+\.html")
POSTED = re.compile(r"<!--\s*POSTED-VERSION:\s*(ACD-\d+\.\d+)\s+(\d{4}-\d{2}-\d{2})\s+(\S+)\s*-->")
REJECTED = re.compile(r"<!--\s*POSTING-REJECTED:\s*(ACD-\d+\.\d+)\s+(\d{4}-\d{2}-\d{2})\s+(LICENSES/rounds/[\w.\-]+\.txt)\s*-->")


def posting_timeline_problems(frozen_text: str) -> list[str]:
    """同じ版の投稿・拒否の証拠が混在したまま、古い投稿だけで 6b を通さない。

    A rejected re-send after an older accepted marker is a real timeline fork: gate
    used to prefer posts and silently ignored the rejection. A second marker of
    either kind is likewise ambiguous, so keep the single current proof in FROZEN.md
    and preserve older attempts in LICENSES/rounds/ instead.
    """
    problems: list[str] = []
    versions = {v for v, _d, _u in POSTED.findall(frozen_text)} | {v for v, _d, _s in REJECTED.findall(frozen_text)}
    for version in sorted(versions):
        posted = [(d, u) for v, d, u in POSTED.findall(frozen_text) if v == version]
        rejected = [(d, s) for v, d, s in REJECTED.findall(frozen_text) if v == version]
        if len(posted) > 1:
            problems.append(f"POSTED-VERSION {version}: 複数の投稿 marker があり、どの 30 日の起点か一意に読めない")
        if len(rejected) > 1:
            problems.append(f"POSTING-REJECTED {version}: 複数の拒否 marker があり、どの拒否の道か一意に読めない")
        if posted and rejected:
            problems.append(f"{version}: POSTED-VERSION と POSTING-REJECTED が混在し、古い投稿を新しい拒否より優先できない")
    return problems

def posted_problems(frozen_text: str, today: datetime.date | None = None) -> list[str]:
    """POSTED-VERSION marker の形と版ごとの一意性を検証する (Check 453b が毎回見る・確定の日まで待たない)。

    同じ版の公開到達日が複数あると gate() は最新の日だけを採用して古い証拠を黙って
    捨てるため、履歴の混在を「30 日経過」と誤って扱える。版ごとに marker を 1 件へ
    限定し、どの公開記録を根拠にするかが一意になるようにする。
    """
    today = today or datetime.datetime.now(datetime.timezone.utc).date()
    bad = []
    records = re.findall(r"<!--\s*POSTED-VERSION:.*?-->", frozen_text, re.S)
    if len(re.findall(r"<!--\s*POSTED-VERSION:", frozen_text)) != len(records):
        bad.append("POSTED-VERSION: 閉じていないか入れ子になった marker がある")
    parsed_versions = [match.group(1) for raw in records if (match := POSTED.fullmatch(raw))]
    for ver in sorted(set(parsed_versions)):
        count = parsed_versions.count(ver)
        if count > 1:
            bad.append(f"POSTED-VERSION {ver}: 同じ版の marker が {count} 件ある —— 公開到達の根拠を 1 件に絞る")
    for raw in records:
        marker = POSTED.fullmatch(raw)
        if not marker:
            bad.append("POSTED-VERSION: marker の版・日付・URL の形が不正")
            continue
        ver, day, url = marker.groups()
        try:
            posted_day = datetime.date.fromisoformat(day)
        except ValueError:
            bad.append(f"POSTED-VERSION {ver}: 届いた日 {day} が実在する日付でない")
            continue
        if posted_day > today:
            bad.append(f"POSTED-VERSION {ver}: 届いた日 {day} が未来")
        if not (L / f"{ver}.txt").exists():
            bad.append(f"POSTED-VERSION {ver}: 凍結した本文 {ver}.txt が無い")
        u = URL.fullmatch(url)
        if not u:
            bad.append(f"POSTED-VERSION {ver}: URL が license-discuss の公開アーカイブの通の形でない ({url[:80]})")
        elif u.group(1) != posted_day.strftime("%Y-%B"):
            bad.append(f"POSTED-VERSION {ver}: 届いた日 {day} と URL の月 {u.group(1)} が合わない")
    bad.extend(posting_timeline_problems(frozen_text))
    return bad


def posted_marker_selftest_errors() -> list[str]:
    """版ごとの marker 一意性を、単一・重複・別版の合成資料で対照する。"""
    import tempfile
    from unittest.mock import patch

    errors = []
    with tempfile.TemporaryDirectory(prefix="acd-posted-marker-") as directory:
        root = Path(directory)
        (root / "ACD-9.8.txt").write_text("fixture\n", encoding="utf-8")
        (root / "ACD-9.9.txt").write_text("fixture\n", encoding="utf-8")
        url98 = "https://lists.opensource.org/pipermail/license-discuss_lists.opensource.org/2026-November/000098.html"
        url99 = "https://lists.opensource.org/pipermail/license-discuss_lists.opensource.org/2026-December/000099.html"
        marker98 = f"<!-- POSTED-VERSION: ACD-9.8 2026-11-30 {url98} -->"
        marker99 = f"<!-- POSTED-VERSION: ACD-9.9 2026-12-01 {url99} -->"
        with patch(__name__ + ".L", root):
            cases = (("single", marker99, False), ("duplicate", marker99 + "\n" + marker99, True),
                     ("different versions", marker98 + "\n" + marker99, False))
            for label, text, expect_duplicate in cases:
                problems = posted_problems(text, datetime.date(2026, 12, 30))
                actual_duplicate = any("同じ版の marker" in item for item in problems)
                if actual_duplicate != expect_duplicate:
                    errors.append(f"{label}: duplicate detection mismatch ({problems})")
    return errors

def rejection_decision_problems(day: str, frozen_text: str, today: datetime.date) -> list[str]:
    """拒否と決定は実在する過去の日付で、決定は理由を記した一意の proceed であること。

    >>> now = datetime.date(2026, 11, 30)
    >>> decision = '<!-- STAGE-6B-DECISION: 2026-01-02 proceed 代替の確認を完了 -->'
    >>> rejection_decision_problems('2026-01-01', decision, now)
    []
    >>> bool(rejection_decision_problems('2026-01-01', decision.replace('2026-01-02', '2027-01-02'), now))
    True
    >>> bool(rejection_decision_problems('2026-99-99', decision, now))
    True
    >>> bool(rejection_decision_problems('2026-01-03', decision, now))
    True
    >>> bool(rejection_decision_problems('2026-01-01', decision + decision.replace('proceed', 'wait'), now))
    True
    >>> bool(rejection_decision_problems('2026-01-01', decision.replace('proceed', 'wait'), now))
    True
    >>> bool(rejection_decision_problems('2026-01-01', decision + '<!-- STAGE-6B-DECISION: 2026-02-01 wait', now))
    True
    """
    try:
        rejected = datetime.date.fromisoformat(day)
    except ValueError:
        return [f"拒否の日 {day} が実在する日付でない"]
    if rejected > today:
        return [f"拒否の日 {day} が判定日 {today} より後"]
    records = re.findall(r"<!--\s*STAGE-6B-DECISION:.*?-->", frozen_text, re.S)
    if len(re.findall(r"<!--\s*STAGE-6B-DECISION:", frozen_text)) != len(records):
        return ["STAGE-6B-DECISION に閉じていないか入れ子になった marker がある"]
    if len(records) != 1:
        return [f"STAGE-6B-DECISION の有効な決定を一意に読めない ({len(records)} 件)"]
    match = re.fullmatch(r"<!--\s*STAGE-6B-DECISION:\s*(\d{4}-\d{2}-\d{2})\s+(proceed|wait)(?:\s(.*?))?-->", records[0], re.S)
    if not match:
        return ["STAGE-6B-DECISION の日付・判断の形が不正"]
    # OSI-APPROVAL-PLAN §4 段 6b (3)。理由の妥当性は人が読む。
    if match[2] == "proceed" and (match[3] or "").strip() in {"", "…", "<理由>"}:
        return ["STAGE-6B-DECISION の proceed に理由が無いか記入例のまま"]
    try:
        decided = datetime.date.fromisoformat(match[1])
    except ValueError:
        return [f"STAGE-6B-DECISION の日 {match[1]} が実在する日付でない"]
    if not rejected <= decided <= today or match[2] != "proceed":
        return [f"STAGE-6B-DECISION が {match[1]} {match[2]} —— 拒否日 {day} 以降、判定日 {today} 以前の proceed が必要"]
    return []


def rejection_problems(day: str, stub: str | None, frozen_text: str, today: datetime.date, root: Path | None = None) -> list[str]:
    """確定時と提出時が同じ拒否の証拠・在庫・決定を確かめる。未来の出来事や複数の決定を成功として読まない
    (凍結前の gate_6b と提出前の gate が同じ根拠を要する)。"""
    root = root or ROOT  # 既定は呼んだ時点の ROOT (clock self-test が一時の tree へ差し替える)
    bad = rejection_decision_problems(day, frozen_text, today)
    if not stub or not re.fullmatch(r"LICENSES/rounds/[\w.\-]+\.txt", stub) or not (root / stub).is_file():
        bad.append("拒否の stub の path が無いか、file が無い")
    else:
        from _lib_rounds_inventory import all_text
        name = re.escape(Path(stub).name)
        if not re.search(rf"(?<![\w.-]){name}(?![\w.-])", all_text(root / "LICENSES" / "rounds")):
            bad.append(f"拒否の stub {Path(stub).name} が rounds/ の在庫表 (INVENTORY-*.md) に無い")
    return bad


def attachment(version: str) -> tuple[int, int, str]:
    """添付の範囲 (凍結本文の区切り線 - × 80 より下・議題 4) の (行数, 語数, SHA-256)。区切り線が無ければ (0, 0, "")。"""
    lines = (L / f"{version}.txt").read_text(encoding="utf-8").split("\n")
    cut = next((i for i, ln in enumerate(lines) if ln == "-" * 80), None)
    if cut is None:
        return 0, 0, ""
    att = "\n".join(lines[cut + 1:])
    return att.count("\n"), len(att.split()), hashlib.sha256(att.encode("utf-8")).hexdigest()


def canonical_attachment_row(submission: str, version: str) -> tuple[str, list[str]]:
    """提出日には引数、Check 472p では先頭の宣言だけを信じず、添付生成と同じ版を照らす。"""
    from prepare_submission_attachment import declared_target
    try:
        target = declared_target(submission)
    except ValueError:
        return "", ["添付: SUBMISSION-TARGET の宣言は独立した行に正しい形で 1 件必要"]
    if target != version:
        return "", [f"添付: 提出対象 SUBMISSION-TARGET は {target}、検査する版は {version}"]
    rows = [line for line in submission.splitlines() if re.match(r"^\|\s*Canonical text\s*\|", line)]
    if len(rows) != 1:
        return "", [f"添付: Canonical text の行が {len(rows)} 個 (1 個が必要)"]
    # 提出用の表には従来どおり行頭の欄が必要。字下げした別の欄も重複に数える。
    from prepare_submission_attachment import canonical_text_row, declared_measurement
    try:
        row = canonical_text_row(submission, f"LICENSES/{version}.txt")
        declared_measurement(row)  # Check 472p も先頭の実測値だけで通さない。
    except ValueError as exc:
        return "", [f"添付: {exc}"]
    return row, []


def attachment_selftest_errors() -> list[str]:
    """一時ファイルで欄の同定と本文の実測を対照する。実在の添付や投稿記録は変えない。"""
    import contextlib
    import io
    import tempfile
    from unittest.mock import patch
    problems = []
    with tempfile.TemporaryDirectory() as directory:
        licenses = Path(directory)
        (licenses / "ACD-1.4.txt").write_text("Header\n" + "-" * 80 + "\nFixture body.\n", encoding="utf-8")
        with patch.dict(globals(), L=licenses):
            lines, words, sha = attachment("ACD-1.4")
            values = f"({lines} lines, {words} words, SHA-256 `{sha}`)"
            marker = "<!-- SUBMISSION-TARGET: ACD-1.4 -->\n"
            other = marker.replace("1.4", "1.6")
            row = f"| Canonical text | `LICENSES/ACD-1.4.txt` {values} |"
            cases = (
                ("valid", row, False),
                ("same target later", row + " `LICENSES/ACD-1.4.txt`", False),
                ("two measurements", row.replace(values, values + " " + values.replace("1 lines", "2 lines")), True),
                ("identical measurements", row.replace(values, values + " " + values), True),
                ("corrected beside malformed", row.replace(values, values.replace("2 words", "2, words") + " " + values), True),
                ("indented second row", row + "\n  " + row, True),
                ("bad grouping", row.replace("2 words", "2, words"), True),
                ("source suffix", row.replace(".txt`", ".txt.invalid`"), True),
                ("other primary", row.replace("ACD-1.4.txt", "ACD-1.0.txt"), True),
                ("other primary with target aside", row.replace("ACD-1.4.txt", "ACD-1.0.txt") + " `LICENSES/ACD-1.4.txt`", True),
                ("conflicting duplicate", row + "\n" + row.replace("ACD-1.4.txt", "ACD-1.0.txt"), True),
                ("identical duplicate", row + "\n" + row, True),
                ("missing row", "", True),
                ("incorrect hash", row.replace(sha, "0" * 64), True),
                ("incorrect count", row.replace(f"{words} words", f"{words + 1} words"), True),
            )
            packets = [(name, marker + text, bad) for name, text, bad in cases]
            # Keep the correct path and measurements in every case. Only the declaration varies.
            packets.extend([
                ("missing target", row, True),
                ("different target", other + row, True),
                ("duplicate target", marker * 2 + row, True),
                ("conflicting target", marker + other + row, True),
                ("malformed second target", marker + "<!-- SUBMISSION-TARGET: unknown -->\n" + row, True),
                ("unfinished target", marker + row + "\n<!-- SUBMISSION-TARGET:", True),
                ("inline example", "Example " + marker + row, True),
                ("different label", marker + "<!-- SUBMISSION-TARGET-NOTE: old -->\n" + row, False),
            ])
            for name, text, bad in packets:
                (licenses / "ACD-1.0.submission.md").write_text(text, encoding="utf-8")
                with contextlib.redirect_stdout(io.StringIO()):
                    actual = attachment_problems("ACD-1.4")
                if bool(actual) != bad:
                    problems.append(name)
    return problems


def attachment_problems(version: str) -> list[str]:
    """提出の日に添付する本文の値を出し、submission.md §A の Canonical text の欄と照らす (2026-11-24・議題 4 の続き)。

    Check 472p は欄の値と再現のコマンドの出力を CI で照らすが、欄が提出対象でない版を指したまま (印を切り替える前) でも、
    提出の日にこの道具が出す版の値と食い違えば止まる。値は提出の文面に写せるよう標準出力にも出す。
    """
    n_lines, n_words, sha = attachment(version)
    print(f"添付: {version}.txt の区切り線より下 —— {n_lines} 行・{n_words:,} 語・SHA-256 {sha}")
    if not n_lines:
        return [f"添付: {version}.txt に区切り線 (- × 80) が無いか、その下が空"]
    sub = (L / "ACD-1.0.submission.md").read_text(encoding="utf-8")
    row, problems = canonical_attachment_row(sub, version)
    if problems:
        return problems
    from prepare_submission_attachment import declared_measurement
    said = declared_measurement(row)
    return [] if said == (n_lines, n_words, sha) else [f"添付: 欄 {said[0]} 行・{said[1]} 語・{said[2][:12]}… / {version} の実測 "
                                                     f"{n_lines} 行・{n_words} 語・{sha[:12]}…"]


def frozen_text_problems(version: str, frozen: str, licenses: Path | None = None) -> list[str]:
    r"""提出する版の全文を FREEZE-DATA の一意の表・行と照合する（添付範囲の照合とは別）。

    >>> from tempfile import TemporaryDirectory
    >>> with TemporaryDirectory() as directory:
    ...     lic = Path(directory)
    ...     path = lic / 'ACD-1.4.txt'
    ...     _ = path.write_text('fixed text\n', encoding='utf-8')
    ...     row = hashlib.sha256(path.read_bytes()).hexdigest() + '  LICENSES/ACD-1.4.txt\n'
    ...     table = '<!-- FREEZE-DATA: fixture -->\n```\n' + row + '```\n'
    ...     variants = [table, table + table, table + '<!-- FREEZE-DATA: unfinished',
    ...                 table.replace(row, row + row), 'LICENSES/ACD-1.4.txt is frozen']
    ...     print([not frozen_text_problems('ACD-1.4', value, lic) for value in variants])
    ...     _ = path.write_text('changed text\n', encoding='utf-8')
    ...     print(not frozen_text_problems('ACD-1.4', table, lic))
    [True, False, False, False, False]
    False
    """
    path = (licenses if licenses is not None else L) / f"{version}.txt"
    tables = re.findall(r"^<!-- FREEZE-DATA:[^\n]*-->\n```\n(.*?)^```$", frozen, re.MULTILINE | re.DOTALL)
    if len(tables) != 1 or len(re.findall(r"<!--\s*FREEZE-DATA:", frozen)) != 1:
        return ["FREEZE-DATA の表が一意の完了したブロックでない"]
    row = rf"^([0-9a-f]{{64}})  LICENSES/{re.escape(path.name)}$"
    hashes = re.findall(row, tables[0], re.MULTILINE)
    # 案は別の AI の PR 4518 (ChatGPT・2026-11-30): 旧版は FROZEN.md のどこかに path の文字列が在れば通し (説明文にだけ path が在る形)、
    #   区切り線より上の bytes の違いも見なかった。CI では Check 453 が同じ表を照らすが、この道具は提出の日に手で回すので、ここでも照らす
    if not path.is_file() or len(hashes) != 1:
        return [f"{version} は凍結した版でない (LICENSES/{version}.txt と、FROZEN.md の FREEZE-DATA の表にその path の行がちょうど 1 つ —— "
                f"いまは {len(hashes)} 行)。確定する版は prepare_version_freeze.py が gate_6b / gate_6c を見る"]
    if hashlib.sha256(path.read_bytes()).hexdigest() != hashes[0]:
        return [f"{version} の全文 SHA-256 が FREEZE-DATA と一致しない"]
    return []


def gate(version: str, today: datetime.date | None = None) -> list[str]:
    # Check 453c の投稿日検査と同じ UTC。JST の日境界で待期や未来の決定を先に通さない。
    today = today or datetime.datetime.now(datetime.timezone.utc).date()
    frozen = (L / "FROZEN.md").read_text(encoding="utf-8")
    out = frozen_text_problems(version, frozen)
    if out:
        return out
    out += posted_problems(frozen, today)
    if out:
        return out
    if len(REJECTED.findall(frozen)) != len(re.findall(r"<!--\s*POSTING-REJECTED:", frozen)):
        return ["POSTING-REJECTED の形が壊れている (版・日付・stub・閉じる印を確認する)"]
    posts = [(d, u) for v, d, u in POSTED.findall(frozen) if v == version]
    rejs = [(d, s) for v, d, s in REJECTED.findall(frozen) if v == version]
    if posts:
        day = max(d for d, _u in posts)
        left = (datetime.date.fromisoformat(day) + datetime.timedelta(days=30) - today).days
        if left > 0:
            out.append(f"段 6b: {version} が license-discuss に届いた {day} から 30 日の窓が、あと {left} 日残っている")
    elif rejs:
        day, stub = max(rejs)
        out += [f"段 6b (拒否の道): {x}" for x in rejection_problems(day, stub, frozen, today, ROOT)]
    else:
        out.append(f"段 6b: {version} を license-discuss に出した記録 (FROZEN.md の POSTED-VERSION marker) が無い —— 30 日の窓が"
                   "始まっていない。投稿はオーナーが自分の言葉で書く (B14)。届いたら公開アーカイブの URL と日付を marker に書く")
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from prepare_version_freeze import gate_6c
    out += [f"段 6c: {x}" for x in gate_6c()]
    out += exhausted_problems(version)
    out += attachment_problems(version)
    return out


def applied_version_note(version: str, licence_text: str) -> str:
    r"""出す版と、このリポジトリが適用している版 (root の LICENSE) が違うときに知らせる文。同じなら空。

    知らせるだけで止めない (2026-12-24・issue 13570): 承認は特定の字に付くので、版が違う日に提出の文面が「使っている
    プロジェクトは 1 件」(register の B2) と書けば、承認を求める字については偽になる (REVISION-PROTOCOL §2 の 2026-12-23 の追記)。
    止めるかどうかは合議で決めることなので、終了コードは変えない。

    >>> tag = 'SPDX-License-Identifier: LicenseRef-ACD-1.5\n'
    >>> applied_version_note('ACD-1.5', tag)
    ''
    >>> 'ACD-1.5 で、出す版 ACD-1.4 と違う' in applied_version_note('ACD-1.4', tag)
    True
    >>> '読めない' in applied_version_note('ACD-1.4', tag + tag)
    True
    """
    from _lib_applied_license import applied_acd_match
    match = applied_acd_match(licence_text)
    if not match:
        return "適用の版: root の LICENSE から適用している版を一意に読めない —— 出す版と同じかを手で確かめる"
    if match[1] == version:
        return ""
    return (f"適用の版: このリポジトリが適用しているのは {match[1]} で、出す版 {version} と違う —— 出す版をこのリポジトリが使っていると"
            "書かない (承認を求める字の利用者の数に、このリポジトリを入れない)。揃えるのは確定の日の適用 (REVISION-PROTOCOL §2)")


def exhausted_problems(version: str, licenses: Path | None = None) -> list[str]:
    """議題 98 (2026-12-08・オーナー「法的なツッコミどころを潰し尽くした上で … 本申請に出します」): 議題 92 の「潰し尽くした」 ——
    その版の台帳の開いている行 0・写しで確かめた最後の 2 回の読みが新しい HIGH・MEDIUM 0・その 2 回が提出する本文 (区切り線より下の
    SHA-256) に当てたもの —— が満たされなければ止める。台帳 (ACD-<版>-LEGAL-HOLES.md) が無ければ止める (無いと黙らない)。"""
    lic = licenses or L
    num = version.removeprefix("ACD-")
    from _lib_legal_holes import exhausted_status, ledger_paths, ledger_text, round_table_problems
    if not ledger_paths(lic, num):
        return [f"潰し尽くした (議題 92・98): {version} の台帳 ACD-{num}-LEGAL-HOLES.md が無い"]
    text = ledger_text(lic, num)
    out = [f"潰し尽くした (議題 92・98): 読みの回の表 —— {x}" for x in round_table_problems(text)]
    sha = attachment(version)[2] if (lic / f"{version}.txt").exists() else None  # 凍結した版の本文が無ければ sha は照らさない
    ok, why = exhausted_status(text, sha)
    if not ok:
        out.append(f"潰し尽くした (議題 92・98): {why}")
    return out


def marker_timeline_selftest_errors() -> list[str]:
    """同じ版の投稿・拒否 marker を一意に保つ合成対照。"""
    posted = "<!-- POSTED-VERSION: ACD-9.9 2026-11-01 https://lists.opensource.org/pipermail/license-discuss_lists.opensource.org/2026-November/1.html -->"
    rejected = "<!-- POSTING-REJECTED: ACD-9.9 2026-11-02 LICENSES/rounds/rejected.txt -->"
    cases = ((posted, False), (posted + posted, True), (rejected + rejected, True), (posted + rejected, True))
    return [f"marker timeline self-test: {text!r}" for text, expected in cases
            if bool(posting_timeline_problems(text)) != expected]

def decision_selftest_errors() -> list[str]:
    """判断の重複・wait・未来の日付で進めないことを確認する。"""
    today = datetime.date(2026, 11, 30)

    def marker(day: str, action: str, reason: str = " 合成の理由 ") -> str:
        return f"<!-- STAGE-6B-DECISION: {day} {action}{reason}-->\n"

    cases = [(marker("2026-11-29", "proceed"), False),
             (marker("2026-11-29", "proceed", ""), True),
             (marker("2026-11-29", "proceed", "\n\t\u3000"), True),
             (marker("2026-11-29", "proceed", " … "), True),
             (marker("2026-11-29", "proceed", " <理由> "), True),
             (marker("2026-11-29", "proceed-later"), True),
             (marker("2026-11-29", "proceed", "\n  理由を\n  複数行で記録"), False),
             (marker("2026-11-29", "proceed") + marker("2026-11-30", "wait"), True),
             (marker("2026-11-29", "wait") + marker("2026-11-30", "proceed"), True),
             (marker("2026-11-30", "wait") + marker("2026-11-29", "proceed"), True),
             (marker("2027-01-01", "proceed"), True), (marker("2026-11-31", "proceed"), True),
             (marker("2026-11-27", "proceed"), True), ("", True),
             (marker("2026-11-30", "wait") + marker("2026-11-30", "proceed"), True),
             (marker("2026-11-29", "proceed") + marker("2026-11-30", "unknown"), True)]
    bad = [f"decision self-test: {text!r}" for text, expected in cases
           if bool(rejection_decision_problems("2026-11-28", text, today)) != expected]
    for day, month, reason in (("2026-11-31", "2026-November", "実在する日付でない"), ("2027-01-01", "2027-January", "未来")):
        text = f"<!-- POSTED-VERSION: ACD-1.4 {day} https://lists.opensource.org/pipermail/license-discuss_lists.opensource.org/{month}/123456.html -->"
        if not any(reason in problem for problem in posted_problems(text, today)):
            bad.append(f"posted date self-test: {day}")
    return bad


def clock_selftest_errors() -> list[str]:
    """同一瞬間の UTC/JST で既定の判定をそろえ、明示 today は保つ。実資料は使わない。"""
    import tempfile
    from unittest.mock import patch
    import prepare_version_freeze as freeze
    import _lib_freeze_gates as gates  # gate_6b の本体はここに在り、L と working_draft を import 時に束ねる
    module = sys.modules[__name__]
    instant = datetime.datetime(2026, 11, 30, 15, 30, tzinfo=datetime.timezone.utc)
    explicit = datetime.date(2026, 12, 1)
    cases = (("waiting", "2026-11-01", None, "あと 1 日"),
             ("elapsed", "2026-10-31", None, None),
             ("future-decision", "2026-11-30", "2026-12-01", "STAGE-6B-DECISION"),
             ("future-rejection", "2026-12-01", "2026-12-01", "拒否の日"),
             ("valid-decision", "2026-11-30", "2026-11-30", None))

    class LocalDate(datetime.date):
        @classmethod
        def today(cls):
            return instant.astimezone(local_zone).date()

    class FixedNow(datetime.datetime):
        @classmethod
        def now(cls, tz=None):
            value = instant.astimezone(local_zone if tz is None else tz)
            return value.replace(tzinfo=None) if tz is None else value

    bad = []
    with tempfile.TemporaryDirectory(prefix="acd-submission-clock-") as directory:
        root = Path(directory)
        lic = root / "LICENSES"
        rounds = lic / "rounds"
        rounds.mkdir(parents=True)
        body = "Synthetic frozen content.\n"
        (lic / "ACD-9.9.txt").write_text(body, encoding="utf-8")
        table = "<!-- FREEZE-DATA: synthetic -->\n```\n" + hashlib.sha256(body.encode()).hexdigest() + "  LICENSES/ACD-9.9.txt\n```\n"
        stub = "LICENSES/rounds/synthetic-rejection.txt"
        (root / stub).write_text("Synthetic rejection.\n", encoding="utf-8")
        (rounds / "INVENTORY-2020-onward.md").write_text("synthetic-rejection.txt\n", encoding="utf-8")
        draft = lic / "ACD-9.9-DRAFT.txt"
        with patch.object(module, "ROOT", root), patch.object(module, "L", lic), \
                patch.object(module, "attachment_problems", return_value=[]), \
                patch.object(freeze, "ROOT", root), patch.object(freeze, "L", lic), \
                patch.object(freeze, "working_draft", return_value=draft), patch.object(freeze, "gate_6c", return_value=[]), \
                patch.dict(gate.__globals__, {"exhausted_problems": lambda *_a, **_k: []}), \
                patch.object(gates, "L", lic), patch.object(gates, "working_draft", return_value=draft):
            for local_zone in (datetime.timezone.utc, datetime.timezone(datetime.timedelta(hours=9))):
                with patch.object(datetime, "date", LocalDate), patch.object(datetime, "datetime", FixedNow):
                    for name, day, decision, expected in cases:
                        header = f"  Changes since the version posted on {day}:\n"
                        if decision is None:
                            month = datetime.date.fromisoformat(day).strftime("%Y-%B")
                            url = f"https://lists.opensource.org/pipermail/license-discuss_lists.opensource.org/{month}/000001.html"
                            marker = f"<!-- POSTED-VERSION: ACD-9.9 {day} {url} -->\n"
                            header += f"    {url}\n"
                        else:
                            marker = (f"<!-- POSTING-REJECTED: ACD-9.9 {day} {stub} -->\n"
                                      f"<!-- STAGE-6B-DECISION: {decision} proceed 合成の理由 -->\n")
                            header += f"    Posting rejected by moderation on {day} {stub}\n"
                        (lic / "FROZEN.md").write_text(table + marker, encoding="utf-8")
                        draft.write_text(header + "\n" + freeze.RULE + "Synthetic body.\n", encoding="utf-8")
                        for label, call in (("submission", lambda today=None: gate("ACD-9.9", today)), ("freeze", freeze.gate_6b)):
                            got = call()
                            if (got != [] if expected is None else not any(expected in item for item in got)):
                                bad.append(f"clock self-test {local_zone}/{name}/{label}: {got}")
                            if call(explicit):
                                bad.append(f"clock self-test {local_zone}/{name}/{label}: explicit today was ignored")
    return bad


def main(argv: list[str]) -> int:
    if len(argv) != 1 or not re.fullmatch(r"ACD-\d+\.\d+", argv[0]):
        print("ERROR: ACD-N.M の形の版を 1 つ指定する。余分な引数は使えない。", file=sys.stderr)
        print(__doc__.split("使い方:")[1].strip(), file=sys.stderr)
        return 2
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from _lib_git_guard import require_unambiguous_origin
    require_unambiguous_origin()  # origin/main が古い作業 branch に解決されないこと (2026-11-23)
    problems = gate(argv[0])
    for p in problems:
        print(f"STOP: {p}")
    licence = ROOT / "LICENSE"
    note = applied_version_note(argv[0], licence.read_text(encoding="utf-8") if licence.is_file() else "")
    if note:
        print(f"NOTE: {note}")
    if not problems:
        print(f"OK: {argv[0]} は段 6b (30 日の窓または拒否の道) と 6c (未読 0・反映・写しの鮮度) を満たす。提出の文面はオーナーが書く (B14)")
    return 1 if problems else 0


if __name__ == "__main__":
    # --help は本処理を走らせずに docstring を出して終わる (2026-11-30・d7: 25 本の道具が --help で本処理を走らせていた —— 書き込む道具も含む)
    import sys as _sys_help
    if any(_a in ("-h", "--help") for _a in _sys_help.argv[1:]):
        print(__doc__ or 'submission_gate.py (docstring なし)')
        _sys_help.exit(0)
    sys.exit(main(sys.argv[1:]))
