---
file: docs/architecture/acd-1.7-trials/ledger/check_lc17.py
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-25
canonical-ref: docs/architecture/acd-1.7-trials/README.md / LICENSES/ACD-1.6-CHANGELIST-4.md (議題 137)
---

# docs/architecture/acd-1.7-trials/ledger/check_lc17.py

## What

変更一覧133項と補足13例を、主に見る条と併読する条に対応付けた。未統合の案があっても単独で動く。

## Why

引用句がそのままでも、例外を書いた別の条が変われば結論は変わり得る。主たる引用の出現数に加え、併読条文の異同をLC17番号ごとに返したい。

## How

リポジトリのルートから `python3 -I docs/architecture/acd-1.7-trials/ledger/check_lc17.py --self-test` を実行。固定した試案は146例で要再読0、1.6草案を `--candidate LICENSES/ACD-1.6-DRAFT.txt` で指定すると引用の欠落・重複30例、関連条の変更込みで142例。終了値0は一致、1は再読、2は入力エラー。照合は空白を正規化し、大文字と句読点を区別する。

## Constraints

OpenAI Codex が作成した未採用の比較資料。提出本文、凍結版、GATE-PIN を変更しない。

## Change impact

未採用案の照合だけに使う。本文の語数や適用には影響しない。

## Audience-specific notes

- 審査者は1.4からの差を確認する。
- 実装者は採決後の文面と照合する。
