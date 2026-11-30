---
file: LICENSES/ACD-1.5-DRAFT.txt
audience: OSI license-review / license-discuss participants, licence reviewers, 監査人, 後任 AI
last-updated: 2026-11-30
canonical-ref: LICENSES/ACD-1.5-CHANGELIST.md / LICENSES/CHANGES-ACD-1.5.txt / LICENSES/ACD-1.4.txt (直前の確定テキスト)
---

# LICENSES/ACD-1.5-DRAFT.txt

## What

**ACD-1.5 の草案（作業場）。** 冒頭が NOT IN FORCE / NOT SUBMITTED / NOT APPLIED と自分で述べる（Check 468）。2026-11-24 から ACD-1.4 の全体を述べ直した本文で、条番号も異なる。変更の一覧は別ファイル `CHANGES-ACD-1.5.txt`、理由と採否は `ACD-1.5-CHANGELIST.md` が持つ。

## Why

1.4 は確定・凍結し、このリポジトリに適用中である。次版の改善はこの 1.5 草案で行い、凍結済みの版の byte は変えない。草案の存在は 1.5 の採用や提出を意味しない。

## How

採った変更は本文・`CHANGES-ACD-1.5.txt`・`ACD-1.5-CHANGELIST.md` に同じ commit で記録する。条の移動は `CLAUSE-MAP-1.4-1.5.tsv`、逐条の説明は `ACD-1.5-CLAUSE-REFERENCE-DRAFT.md` に当てる。Check は `_lib_draft_counts.with_changes()` で別ファイルの一覧を冒頭へ戻して読み、468n が箇条の申告と 1.4 からの本文の差を、468s が CHANGELIST 主表の語数合計を照らす。

## Constraints

純 ASCII・義務語なし・gap を担う条項の marker を保つ（Check 468 / 468d / 468g / 468j）。

## Change impact

本文と変更一覧は `ACD-1.5-GATE.md` の固定の対象で、変更すると門の日数と読み直しに影響する。確定・提出対象の変更は同文書と CHANGELIST の条件に従い、`prepare_version_freeze.py` で確かめる。確定版の冒頭には変わりうる事実を書かない。

## Audience-specific notes

- **後任 AI 向け**: Check 468 の対象 path はこの file。2026-11-01 から path は導出される（冒頭で HAS BEEN FROZEN を名乗らない `ACD-*-DRAFT.txt` がちょうど 1 つのとき、それが対象）ので、確定しても手で向け直す必要はない。0 個または 2 個以上なら RED になる。
