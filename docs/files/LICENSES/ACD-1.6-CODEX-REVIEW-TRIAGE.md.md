---
file: LICENSES/ACD-1.6-CODEX-REVIEW-TRIAGE.md
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-CHANGELIST-4.md / LICENSES/ACD-1.6-CODEX-ISSUES.md
---

# LICENSES/ACD-1.6-CODEX-REVIEW-TRIAGE.md

## What

Codex が出した「ACD 1.7 審査検証」の PR 102 本（異論表の O の行ごとの札 100 枚、照合の道具 1、索引 1）の「判定に使う事例」と「Reviewer note」を 1 PR 1 行で逐語に写し、異論表の答えが事例に答えているかの照らしと行き先を付けた表。

## Why

札の木は異論表の O の行と 1.6 草案の行の sha256 を pin する形で、異論表を直すたびに赤になるか古いまま黙り、異論表と並ぶ 2 つ目の O の面になる。議題 140 で、札を入れずに事例をこの表へ写してから PR と issue を閉じることにした（議題 135 の CODEX-ISSUES と同じ型）。

## How

行ごとに PR・issue・異論表の行・題・事例・Reviewer note・照らし・行き先。照らしは読むだけの agent 8 体の結果をドシエが 1 行に縮めたもので、草案の句は grep で確かめたものだけ。異論表は 1.4 の番号、照らしの列は 1.6 の番号。

## Constraints

- 異論表の答えの足しと採否は決めていない。答えの足しは 1.7 を開いた後に異論表の持ち主が行う。
- 表の事例と note は写した時点の札の文で、後から直さない。

## Change impact

- 異論表の行に答えを足した PR は、この表のその行の「行き先」に PR の番号を書き足す（機械層が Check 471 の型で照らす）。

## Audience-specific notes

- **ai**: 閉じた札を開け直さずに中身を読むには、この表から入る。
- **human (新卒)**: 「照らし」の列は異論表の答えが誤りだという判定ではなく、Codex の組んだ場面に答えているかの判定。
- **監査人**: 統合が閉じる前に、札の事例と表の行を照らす（議題 140）。
