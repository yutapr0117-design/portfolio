---
file: docs/architecture/acd-1.8-trials/RECHECK-CHANGE-LISTS.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-29
canonical-ref: docs/architecture/acd-1.8-trials/RECHECK-CHANGE-LISTS.md / LICENSES/CHANGES-ACD-1.7.txt / LICENSES/CHANGES-ACD-1.7-FROM-1.0.txt
---

# docs/architecture/acd-1.8-trials/RECHECK-CHANGE-LISTS.md

## What

1.7 の変更の一覧 2 冊（1.4 からと 1.0 から）の全項を 1.8 草案の字に当て、誤りか不足になる項・直し・新しい項の英文の下書きを並べた作業の表。一覧そのものではない。

## Why

1.5 と 1.6 は、変更の一覧の不備で門に落ちた。1.8 の一覧は 1.7 の一覧から作るので、動いた字に合わない項を先に数えておく。

## How

Claude Duet が書いた（issue 21907）。別の読み手 2 体が 1 冊ずつ全項を読み、報告を条の字に当て直して残した。

## Constraints

固定した 1.7 の一覧は変えない。英文は下書きで、1.8 の確定した字に当て直してから使う。法律家は見ていない。

## Change impact

この file を変えても草案も一覧も動かない。1.8 の字を採ったら、当てた版を書いた冒頭の行と、該当する行を直す。

## Audience-specific notes

- 審査者: 未確定の作業場。
- 実装者: 1.8 の一覧を書く日に、まず 1 の表を上から消し込む。
