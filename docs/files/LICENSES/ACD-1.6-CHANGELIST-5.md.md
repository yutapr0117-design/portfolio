---
file: LICENSES/ACD-1.6-CHANGELIST-5.md
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-23
canonical-ref: LICENSES/ACD-1.6-CHANGELIST.md / LICENSES/ACD-1.6-CHANGELIST-4.md / LICENSES/README.md
---

# LICENSES/ACD-1.6-CHANGELIST-5.md

## What

1.6 の CHANGELIST の 5 冊目。合議の記録の議題 149 からの行の置き場（取り置いた議題 141 を 1.6 の記録に置くときも）。切った日（2026-12-23）に移した行は 0 で、表は見出しだけで始まる。議題 117〜148 は 4 冊目、104〜116 は 3 冊目、68〜103 は 2 冊目。

## Why

4 冊目は議題 148 の決定の行と議題 146 の〔補い〕（PR 12396）、この冊を切ったときの前書きの直しで 139,458 バイトになり、byte の advisory（Check 495・140,000）まで 542 バイトになった（切った PR を書いた時点の見積もりは 139,365 で、前書きの直しの 93 バイトを入れていなかった）。決定の行は平均 4 KB なので次の 1 行で越える。予算を上げて黙らせず、2〜4 冊目と同じ型で新しい冊を切った（統合・ドシエの知らせ・2026-12-23）。行を移さなかったのは、4 冊目の議題 117〜148 を名指す文（議題 137 の受け方を書いた Codex の束の file を含む）を書き換えずに済ませるため。

## How (usage)

議題 149 からの決定を引くときはこの冊を名指す。新しい議題の行はこの冊の表の末へ足す（1 行に 1 議題・手順は元の冊の議題 0）。

## Constraints

行は足すだけで、足した行は無改変。合議の記録の道具（`_lib_agenda_refs`・`_lib_freeze_despite`・`list_open_items.py` ほか）は `ACD-*-CHANGELIST*.md` の glob で各冊を読むので、この冊を足しても道具は変えない。byte の予算は床（10 万バイト）を越えたら 1〜4 冊目と同じ 140,000 / 200,000 で登録する。

## Change impact

元の冊の合議の記録の節の冒頭、3 冊目・4 冊目の冒頭、`LICENSES/README.md` の索引、`docs/architecture/file-size-budget.md` の 4 冊目の注がこの冊を指す。

## Audience-specific notes

- 監査人: 4 冊目の行は 1 字も動いていない（git の差で 4 冊目の変更が冒頭の 3 行だけであることを確かめられる）。
