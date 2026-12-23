---
file: docs/architecture/acd-1.7-trials/check_scope.py
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-23
canonical-ref: docs/architecture/acd-1.7-trials/README.md / LICENSES/ACD-1.6-CHANGELIST-4.md (議題 137)
---

# docs/architecture/acd-1.7-trials/check_scope.py

## What

S000 は同条の既存案を単独で照合し、重ならない短縮案の合成後に同じ句を再確認する。

## Why

OpenAI Codex が生成した未採用の比較案で、人も法律家も起草していない。提出する本文 (どの版の ACD) の一部ではなく、1.7 は確定していない。議題 137 の比較資料として、短縮によって読みが変わる箇所を探す。

## How

`python3 -I docs/architecture/acd-1.7-trials/check_scope.py --self-test` で照合する。 既存案の番号は同じ試案集を参照する。

## Constraints

提出する本文の一部ではない。凍結した版・1.6 草案・GATE-PIN の対象には触れない。負例は採らない。

## Change impact

条文を変えた場合は句と反例を当て直し、既存案の更新時は比較結果を取り直す。法的効果の同一性は別途検討する。

## Audience-specific notes

- 審査者向けの外部資料ではない。
- 実装者は議題 136 の物差しで採否を検討する。
