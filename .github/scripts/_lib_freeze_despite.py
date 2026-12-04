#!/usr/bin/env python3
"""_lib_freeze_despite.py — 落ちた門の版を「提出しない・適用の版」として確定する口の判定 (議題 66・2026-12-04)。

prepare_version_freeze.py の `--despite-failed-gate <議題>` が使う。オーナーの依頼 (2026-12-04)「リポジトリへの適用も凍結した ACD-1.5」と、
2026-12-04 の門の読みの不合格 (席 A の無い HIGH 2) を両立させる —— 落ちた事実を消さず、門で読まれた本文そのものを、提出の候補でない
適用の版として凍結する。確定の道具が advisory の予算 900 を越えないよう、判定と自己検査をここに置いた。
"""
from __future__ import annotations

from pathlib import Path

RULE = "-" * 80


def despite_failed_gate(undone: list[str], agenda: str, not_for_submission: bool, v: str, lic: Path,
                        draft_text: str, gate_note: str | None = None) -> tuple[list[str], str | None]:
    """落ちた門の版を「提出しない・適用の版」として確定する口 (議題 66・2026-12-04・オーナーの依頼「適用は凍結した ACD-1.5」)。

    返り値は (残る止め, 凍結の冒頭に書く箇条)。口が通すのは、門の不合格 (「門: 門に落ちている」) と、落ちた門では書かない EFFECT-DIFF
    の印の無さ・印の high の問題だけ。ほかの止め (基準の版・読み手の数・仕分けの無い差・本文の移動) は残す。条件: --not-for-submission と
    併用・議題の行が合議の記録 (ACD-*-CHANGELIST*.md) に在る・GATE-RESULT が落ちた結果・草案の本文の body-sha256 が GATE-PIN の値
    (門で読まれた本文) と一致する —— 落ちた事実を消さず、読まれた本文そのものを凍結する。
    """
    import _lib_agenda_refs
    from moved_clauses import body_sha
    import _lib_gate_pin as gate
    stop = []
    if not not_for_submission:
        stop.append("--despite-failed-gate は --not-for-submission と併用する (落ちた門の版は提出の候補にしない)")
    owned = set()
    for f in sorted(lic.glob("ACD-*-CHANGELIST*.md")):
        owned |= _lib_agenda_refs.owned_agendas(f.read_text(encoding="utf-8"))
    if agenda not in owned:
        stop.append(f"議題 {agenda} の行が合議の記録 (ACD-*-CHANGELIST*.md) に無い")
    gt = gate.gate_file(v).read_text(encoding="utf-8") if gate.gate_file(v).exists() else ""
    pin, r = gate.PIN.search(gt), gate.RESULT.search(gt)
    if not r or not r["date"] or not gate.failed(r):
        stop.append(f"ACD-{v}-GATE.md に落ちた結果が無い (この口は落ちた門の版だけに使う)")
    if not pin or body_sha(draft_text) != pin["body"]:
        stop.append("草案の本文が門で読まれた本文 (GATE-PIN の body-sha256) と違う —— 読まれていない本文を凍結しない")
    passable = ("門: 門に落ちている", "ACD-" + v + "-EFFECT-DIFF.md に印", "ACD-" + v + "-EFFECT-DIFF.md: 門に落ちている")
    stop += [x for x in undone if not x.startswith(passable)]
    note = None
    if gate_note is not None:
        # 本文が書いた文で置き換える (2026-12-04・本文の依頼)。落ちた日・門の記録の名指し・「出す版は別」を落とした文は通さない。
        #   「出す版は別」は "not a candidate for submission" でも "… remains the version to be submitted" でもよい (議題 68: 承認される
        #   べき理由を先に置く文へ替え、「提出の候補でない」の否定の語を「出す版は後の版」の事実で言う形を通す)
        says_other = ("not a candidate for submission" in gate_note) or ("remains the version to be submitted" in gate_note)
        if not (r and r["date"] and r["date"] in gate_note and f"LICENSES/ACD-{v}-GATE.md" in gate_note and says_other):
            stop.append(f"--gate-note は門の読みの日・LICENSES/ACD-{v}-GATE.md・出す版が別であること (\"not a candidate for submission\" か "
                        "\"remains the version to be submitted\") を含むこと (落ちた事実と提出しないことを冒頭から消さない)")
        return stop, gate_note
    if r and r["date"]:
        note = (f"This text was read once at the gate before any change of the version submitted to OSI "
                f"(LICENSES/ACD-{v}-GATE.md) and did not pass on {r['date']}: {r['high']} differences rated HIGH were not "
                f"adequately listed. It is frozen and applied to this repository by the decision recorded as agenda {agenda}; it is "
                "not a candidate for submission.")
    return stop, note


def selftest_errors() -> list[str]:
    """一時の LICENSES で、落ちた門の口が通すもの・止めるものを当てる (議題 66・本物の門と草案は読まない)。"""
    import tempfile
    from unittest.mock import patch
    import _lib_gate_pin as gate
    import moved_clauses
    errors = []
    draft = "header\n" + RULE + "\n  1.1 Fixture clause.\n"
    body = moved_clauses.body_sha(draft)
    fail = "<!-- GATE-RESULT: date=2026-12-04 unlisted-high=2 partly-high=0 listed-high=0 listed-high-agreed=0 models=a,b reports=r.txt -->"
    passed = fail.replace("unlisted-high=2", "unlisted-high=0")
    pin = f"<!-- GATE-PIN: version=9.9 since=2026-11-27 days=7 body-sha256={body} changes-sha256={'0' * 64} text-sha256={'0' * 64} prompt-sha256={'0' * 64} -->"
    gate_stop = ["門: 門に落ちている (一覧に無い HIGH 2)。出す版は替えず、3 つ目の門は作らない",
                 "ACD-9.9-EFFECT-DIFF.md に印 (<!-- EFFECT-DIFF: … -->) が無い"]
    cases = [("通る", True, "66", fail, draft, gate_stop, True),
             ("提出の版では使えない", False, "66", fail, draft, gate_stop, False),
             ("議題の行が無い", True, "99", fail, draft, gate_stop, False),
             ("合格した門には使わない", True, "66", passed, draft, gate_stop, False),
             ("読まれていない本文", True, "66", fail, draft.replace("Fixture", "Changed"), gate_stop, False),
             ("ほかの止めは残す", True, "66", fail, draft, gate_stop + ["ACD-9.9-EFFECT-DIFF.md に仕分けの無い差が 3 件ある"], False)]
    with tempfile.TemporaryDirectory(prefix="acd-despite-gate-") as td:
        root = Path(td)
        lic = root / "LICENSES"
        lic.mkdir()
        (lic / "ACD-9.9-CHANGELIST.md").write_text("| 2026-12-04 | 66. 落ちた門の版を適用の版として凍結 | 5/0/0 |\n", encoding="utf-8")
        for name, nfs, agenda, result, text, undone, ok in cases:
            (lic / "ACD-9.9-GATE.md").write_text(pin + "\n" + result + "\n", encoding="utf-8")
            with patch.object(gate, "ROOT", root):
                stop, note = despite_failed_gate(undone, agenda, nfs, "9.9", lic, text)
            if (not stop) != ok or (ok and not (note and "did not pass on 2026-12-04" in note and "agenda 66" in note)):
                errors.append(f"{name}: stop={stop} note={note}")
        (lic / "ACD-9.9-GATE.md").write_text(pin + "\n" + fail + "\n", encoding="utf-8")
        own = ("This text rewrites ACD-9.8 in fewer words; ACD-9.8 remains the version to be submitted. At a gate on 2026-12-04 "
               "(LICENSES/ACD-9.9-GATE.md), one reader found differences in effect that the list does not describe.")
        for name, given, ok in (("本文の文で置き換える", own, True), ("限定を落とした文は止める", "This text was read at a gate.", False),
                                ("門の記録の名指しを落とした文は止める", own.replace(" (LICENSES/ACD-9.9-GATE.md)", ""), False)):
            with patch.object(gate, "ROOT", root):
                stop, note = despite_failed_gate(gate_stop, "66", True, "9.9", lic, draft, given)
            if (not stop) != ok or (ok and note != own):
                errors.append(f"{name}: stop={stop} note={note}")
    return errors
