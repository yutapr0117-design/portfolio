#!/usr/bin/env python3
"""mutation_samples_common.py — mutation_samples*.py が共有する値と、anchor の当て方

持つもの (mutation のデータは持たない):
  1. パスの定数 (ROOT / CHECK)。循環 import を避けるための単一の定義。
  2. 版から導く値 (CURRENT_DRAFT・CURRENT_CHANGES・FROZEN_PREVIOUS・UNIQUE_READING・APPLIED_ID・SUBMISSION_TARGET・NEXT_CHECK・NO_OTHER_SIDE)。
     版を確定した日・提出対象を替えた日に、版を決め打ちした mutation が的を外して黙って SURVIVED するのを防ぐ (2026-10-26 の 468i・11-24 の 2 件)。
  3. anchor の当て方 (find_spans / apply_mutation)。Check 362・420・mutation_probe・prepare_version_freeze が同じ当て方を使う。
2026-11-29: 予算 60 行は 1 だけを持っていた頃の値で、2・3 を足した後は advisory が鳴り続けていた —— 役に合わせて 110 (いまの 1 割強の余裕) にした (file-size-budget.md)。
"""
from __future__ import annotations

import re
from _lib_applied_license import applied_acd_match
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CHECK = ROOT / ".github" / "scripts" / "check_repository_consistency.py"

# 作業中の草案 (pointer でない ACD-*-DRAFT.txt がちょうど 1 つ)。Check 468 と同じ規則で導出する。
# 版番号を決め打ちした mutation は、版を確定した日に的を外す (2026-10-26 の週次 probe で 468i が
# SURVIVED)。草案を指す mutation はこの 3 つから組み立てる。定まらなければ存在しない名前になり、
# Check 362 (anchor 解決) が RED にする。
def _current_draft():
    cands = [p for p in sorted((ROOT / "LICENSES").glob("ACD-*-DRAFT.txt"))
             if "HAS BEEN FROZEN" not in p.read_text(encoding="utf-8").split("\n", 1)[0]]
    return cands[0] if len(cands) == 1 else ROOT / "LICENSES" / "ACD-UNRESOLVED-DRAFT.txt"


CURRENT_DRAFT = _current_draft()
_m = re.match(r"ACD-(\d+)\.(\d+)-DRAFT\.txt$", CURRENT_DRAFT.name)
CURRENT_DRAFT_VER = f"{_m.group(1)}.{_m.group(2)}" if _m else "0.0"
# 草案の冒頭の変更一覧は 2026-11-20 に草案の外へ出した (CHANGES-ACD-N.M.txt・案 A)。一覧の文を find にする mutation はここを向く
CURRENT_CHANGES = CURRENT_DRAFT.with_name("CHANGES-" + CURRENT_DRAFT.name.replace("-DRAFT.txt", ".txt"))
PREVIOUS_VER = f"{_m.group(1)}.{int(_m.group(2)) - 1}" if _m and int(_m.group(2)) > 0 else "0.0"
FROZEN_PREVIOUS = ROOT / "LICENSES" / f"ACD-{PREVIOUS_VER}.txt"
# 一意に定める台帳 (Check 468ac / 468ad が読む file・measure_legal_uncertainty.section19 と同じ選び方)。版の台帳が増えた日に、
#   名で書いた mutation は前の版を打ち続け、find が残るので 362 は黙る (2026-11-24: 1.5 の台帳ができて 2 件が SURVIVED になった)
UNIQUE_READING = sorted((ROOT / "LICENSES").glob("ACD-1.*-UNIQUE-READING.md"))[-1]

# LICENSE が宣言する適用中の版。適用する版を上げる日に mutation が的を外さないよう導出する。
_ml = applied_acd_match((ROOT / "LICENSE").read_text(encoding="utf-8"))
APPLIED_ID = _ml.group(1) if _ml else "ACD-UNRESOLVED"
_pd = ROOT / "LICENSES" / f"{APPLIED_ID}-DRAFT.txt"
_mp = re.search(r"frozen on (\d{4}-\d{2}-\d{2})", " ".join(_pd.read_text(encoding="utf-8").split())) if _pd.exists() else None
APPLIED_DATE = _mp.group(1) if _mp else "UNRESOLVED"

# 提出対象の版 (submission.md の marker)。marker を切り替える日に mutation が的を外さないよう導出する。
_mt = re.search(r"<!-- SUBMISSION-TARGET: (ACD-\d+\.\d+) -->", (ROOT / "LICENSES" / "ACD-1.0.submission.md").read_text(encoding="utf-8"))
SUBMISSION_TARGET = _mt.group(1) if _mt else "ACD-UNRESOLVED"

# 実装の最大番号 + 1。「まだ無い Check」を指す mutation はこれで組み立てる。489 と決め打ちした Check 45c の
# mutation は、本物の 489 を足した日に 45c ではなく別の Check で捕まり、probe が MISATTRIBUTED で落ちた
# (2026-11-04)。走査は _aggregate_check_numbers と同じ section header の形。
NEXT_CHECK = 1 + max(int(n) for p in (ROOT / ".github" / "scripts").glob("check*.py")
                     for n in re.findall(r"^\s*#\s*──\s*(\d+)\.", p.read_text(encoding="utf-8"), re.M))


def _no_other_side() -> str:
    """register の B のうち、英語の行に "Other side:" が無く日本語の行に「逆側」が無い最初のもの (Check 503 の mutation の的)。

    B3 を名で書いていたら、2026-11-24 に B3 の英語の行へ Other side: が入り、足した「逆側」を 503 が咎めなくなって SURVIVED になった。
    """
    t = (ROOT / "LICENSES" / "ACD-OSI-BOTTLENECKS.md").read_text(encoding="utf-8")
    en = {m.group(1): m.group(0) for m in re.finditer(r"^\| (B\d+) \|.*$", t, re.M)}
    for m in re.finditer(r"^\| \*\*(B\d+)\*\* \|.*$", t, re.M):
        if "逆側" not in m.group(0) and "Other side:" not in en.get(m.group(1), ""):
            return m.group(1)
    return "B0"  # 無ければ Check 362 が anchor の不在で RED にする (黙って別の行を打たない)


NO_OTHER_SIDE = _no_other_side()

def no_section_numbered(number: str):
    r"""mutation の前提 (premise): LICENSES/*.md のどの見出しも節 <number> を持たない (Check 471 (e) の _allnum471 と同じ見出しの形)。

    「存在しない番号を足す」型の mutation は、試作の冊や記録の冊の節が伸びると、足した番号が実在の節へ解決して SURVIVED に見える
    (2026-12-05: 試作の冊に「## 42.」が増え、471 (e) の mutation の §42 が解決した)。probe は当てる前にこの前提を確かめ、崩れていれば
    STALE と名指して止める (黙って SURVIVED と数えない・統合の提案)。

    >>> import re
    >>> bool(re.match(_HEAD_RE, "## 42. T217 —— …")) and bool(re.match(_HEAD_RE, "### §9k. …"))
    True
    """
    def premise() -> tuple[bool, str]:
        for p in sorted((ROOT / "LICENSES").glob("*.md")):
            for line in p.read_text(encoding="utf-8").split("\n"):
                m = re.match(_HEAD_RE, line)
                if m and m.group(1) == number:
                    return False, f"{p.name} の見出しが節 {number} を持つ"
        return True, ""
    return premise


_HEAD_RE = r"^#{1,6}\s+\**\s*\u00a7?\s*([0-9]+(?:\.[0-9]+)*[a-z]{0,2}|[A-Z](?:\.[0-9]+)*[a-z]{0,2})[ .\uff0e\u3000]"


def find_spans(m: dict, text: str) -> list[tuple[int, int]]:
    """mutation の find が当たる範囲。まず逐語で当て、無ければ作業中の草案に限り、空白 (折り返しと字下げ) を畳んで当てる。

    草案の本文は議題の束ごとに折り返しが動く。語を 1 つも変えない折り直しで anchor が切れ、2026-11-24 の 1 日に 5 回付け替えた
    (行をまたがない短い句へ直しても、次の束で句の途中に改行が来る)。語の並びが同じなら当たる形にする。行の配置が的の mutation
    (468l の 80 桁) は find に改行を持つので逐語でしか当てない。
    """
    if m["find"] in text:
        out, i = [], text.find(m["find"])
        while i >= 0:
            out.append((i, i + len(m["find"])))
            i = text.find(m["find"], i + len(m["find"]))
        return out
    if m["file"] != CURRENT_DRAFT or "\n" in m["find"] or len(m["find"].split()) < 2:
        return []
    return [x.span() for x in re.finditer(r"\s+".join(re.escape(w) for w in m["find"].split()), text)]


def apply_mutation(m: dict, text: str) -> str | None:
    """最初の当たりを replace に替えた文。当たらなければ None (probe は DRIFT と報告する)。"""
    sp = find_spans(m, text)
    if not sp:
        return None
    a, b = sp[0]
    return text[:a] + m["replace"] + text[b:]
