---
file: .github/scripts/census_board_minutes.py
audience: ai, human, auditors
last-updated: 2026-12-25
canonical-ref: LICENSES/ACD-1.6-CHANGELIST-5.md (議題 155) / LICENSES/ACD-1.0.review-readings-14.md (§1.601 からの議事録の読み) / .github/scripts/census_decision_statements.py
---

# .github/scripts/census_board_minutes.py

## What

OSI の理事会の議事録の写し（HTML・repo の外）を行に切り、ライセンスの行と決定の語を持つ行を頁ごとに数え、決定の行のうち冊と 6 語連鎖の一致が 0 のものを書き出す道具。同じ中身の頁は 1 つに畳み、サイトの枠の行は数えない。

## Why

議題 155（2026-12-24・5 / 0 / 0・B）: 議事録は決める側の文書の中心だが、物差し（英語の 6 語連鎖）は、冊が言い換えで持つ決定を「未読」と出す。提出のゲート 6c の BLOCKING には数えず、読む順の材料として数える。リストの census とは入力の形が違う（HTML・単位は頁）ので、別の道具にした。

## How

`h2t` は採掘の道具と同じ規則で HTML を行に切る（rounds/ の議事録の写しの行番号が、この切り方に乗っている）。`licence_lines` が数える行を選び、`frame_lines` が写しの半分以上の頁に出る行を枠として外す。`page_key` がライセンスの行の中身で頁を畳む。冊との一致は、追跡された `LICENSES` の .md と .txt の 6 語連鎖に当てる。`scan <out.json>` が頁ごとの数と一致 0 の行を書く。

## Constraints

写しは `MINUTES_CACHE`（既定 `~/osi-fetch/fetch/2026-10-17/minutes`）に在り、CI には無い。取得は 2026-10-17 の 1 回きりで、その後の回は数えの外。「一致 0」は「読んでいない」を意味しない。固定の一覧と読了の記録（写しが在り節が引く頁・語で当てて読んだ頁の 2 種類）は、まだ持たない —— 次の増分。

## Change impact

いまは、どの Check もこの道具の出力を読まない。`--self-test`（doctest 7 例）を Check 489 の表が回す。

## Audience-specific notes

- **AI**: 2026-12-25 の main で、写し 286 file・畳んだ頁 279・ライセンスの行 1,224・決定の語を持つ行 473・一致 0 の行 93（68 頁）。採掘の 12-23 の数（1,856 行・一致 0 かつ決定の語つき 213 行・109 本）とは定義が違う（枠の行と印の行を外す・決定の語を 7 つ足した・冊に議事録の写し 47 頁が増えた）。
- **監査人**: 行の切り方と外す行の規則は、道具の docstring と doctest が持つ。
- 2026-12-25（機械層・採掘の注文 3 つ）: (1) 冊が頁の写しを名指す頁の一致 0 の行を、別に数える（対応は写しの頭の file 名）。(2) 出席の欄・「Motion to approve or reject …」の議題・「Resolution R2: Licence Approval Committee」の題を、決定の行から外す。(3) `pin` が固定の一覧 `LICENSES/MINUTES-PAGES.txt` を、頁ごとの読みの種類つきで書く（`_lib_minutes_pages.py`）。
