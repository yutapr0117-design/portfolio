---
file: docs/architecture/acd-1.7-trials/check_mx17_questions.py
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-25
canonical-ref: docs/architecture/acd-1.7-trials/README.md / docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md
---

# docs/architecture/acd-1.7-trials/check_mx17_questions.py

## What

ACD 1.7 MX17-153｜実務家向け27問を台帳の行と試案の引用に照合する。OpenAI Codex 作成。議題137の未採用資料。本文、凍結版、GATE-PIN、提出資料を変更しない。

## Why

台帳の並びが変わると、リンクが開いても別の論点を指し得る。設問の数だけでは重複による欠落も分からない。

## How

試案のディレクトリで `python3 -I -B check_mx17_questions.py` を実行。1件から照合できる。全件がそろった場合は `--complete` で欠落もエラーにする。

発議9直後の `bd26ebe1ec85` に固定して27件の台帳番号、参照行、2条の位置、本文の引用、設問の区分を検査した。欠落・重複・参照行のずれなど8件の異常を検出。

## Constraints

資料は `review-questions/` 以下。台帳や試案の行が移動した場合は `--ledger` と `--trial` で基準版のファイルを指定できる。回答の正しさは判定しない。

## Change impact

試案を読むための補助資料。採否や法的効果は判断しない。

## Audience-specific notes

- 起草者は文言と事例を対照する。
- 監査人は対象の版と入力範囲を確認する。
