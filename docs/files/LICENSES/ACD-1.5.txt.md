---
file: LICENSES/ACD-1.5.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-04
canonical-ref: LICENSES/ACD-1.5-CHANGELIST.md / LICENSES/FROZEN.md
---

# LICENSES/ACD-1.5.txt

## What

ACD-1.5 の確定した英語本文。2026-12-04 に草案から確定・凍結した。直前の確定版は ACD-1.4。

## Why

採用や審査で参照するテキストの版を一意に定める。

## How

prepare_version_freeze.py が草案の本文と確定ヘッダから作る。変更の理由と確定時の草案ヘッダは `ACD-1.5-CHANGELIST.md` で読む。

## Constraints

FROZEN.md の FREEZE-DATA が本文のbyteを固定する。凍結した本文を直接改訂しない。

## Change impact

改善は `ACD-1.6-DRAFT.txt` で行い、確定済みの説明はその版を名指して書く。

## Audience-specific notes

- **監査人**: この説明が指すfileの版・状態・根拠を原本で確認する。
