---
file: .github/scripts/_lib_triage_dests.py
audience: ai, human, auditors
last-updated: 2026-12-21
canonical-ref: .github/scripts/checks_license_references.py (Check 471n) / LICENSES/ACD-1.6-CODEX-REVIEW-TRIAGE.md
---

# .github/scripts/_lib_triage_dests.py

## What

Check 471n (ADVISORY) の読み口。外の AI の札を写した表（いまは `LICENSES/ACD-1.6-CODEX-REVIEW-TRIAGE.md`）の最後の列「行き先」の名指しが、名指した先に在ることを照らす: 異論表（`ACD-1.0.objection-map.md`）の O / J の行・行き先の「異論表 ON」が行の O と同じこと・台帳の 4 冊の LH・`ACD-1.0.against-2.md` の表の番号・`docs/architecture/acd-1.7-trials/` の試案の番号・1.6 草案の §。「候補」「取り置き」と書いた行き先（まだ作られていない LH・errata の番号）は誤りに数えず、別に数える。

## Why

議題 140（2026-12-21）で Codex の「審査検証」102 本を札の木として入れず、表へ写して閉じた。札の木を入れなかった理由の 1 つは、異論表の行と草案の行の sha256 の pin が、行が動くと黙って古くなることだった。表の行き先も同じ型で古くなる（異論表の番号・台帳の分冊・試案の改名）ので、表の側で照らす。議題 140 の条件「行き先の照らし（471 の型）」。

## How

`dest_problems(table, orows, lhs, against2, trials, secs)` が表の行（`| 行 | PR | issue |` で始まる）ごとに名指しを抜き出し、集合に当てる。`triage_dest_problems(root)` が木から集合を作る。`python3 .github/scripts/_lib_triage_dests.py` で doctest と main の木の結果を出す。

## Constraints

- 行き先の文の中身（その行で答えが出るか）は照らさない —— 判じはドシエの表の「照らし」の列が持つ。
- 表の事例と Reviewer note は写した時点の文で、外れが出ても直すのは行き先の列だけ。
- 別の表を足すときは `TABLES` に名を足す。

## Change impact

別の表を足すと 471n の対象が増える。照らす集合の作り方（異論表の行の形・台帳の冊の名）を変えるときは、471m と同じく main の木で外れの数を測り直す。

関連: `.github/scripts/_lib_agenda_refs.py`（471m・同じ型の名指しの照らし）・`LICENSES/ACD-1.6-CHANGELIST-4.md`（議題 140）。

## Audience-specific notes

- 2026-12-21: 作成（機械層 b4c023・議題 140 の条件）。main の木で 102 行・外れ 0・候補 / 取り置き 5。

- 2026-12-22: 台帳は作業場の版から `ledger_text` で読む（1.7 は 1.6 の 4 冊を引き継ぐ・#10159）。表の行き先の「1.6 草案」は、確定の後は凍結した `ACD-1.6.txt` へ読み替える（`table_draft`・統合の判断: 表は書いた時の本文を指す歴史の記録で、行は書き換えない）。`ACD-1.6.txt` を仮に置いて、102 行・外れ 0 を確かめた。
