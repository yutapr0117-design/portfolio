---
file: docs/architecture/acd-1.7-trials/list-blind-reads/README.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-25
canonical-ref: LICENSES/ACD-1.6-CHANGELIST-5.md (議題 173)
---

# docs/architecture/acd-1.7-trials/list-blind-reads/README.md

## What

作成: Claude（統合 57dc47）。`list-blind-reads/` の入口 —— 渡した字・問い・読み手・突き合わせの結果 9 つ・採らなかった物・限り。

## Why

1.6 の門は、変更の一覧の中の 2 項の食い違いで落ちた。1.7 の一覧を、書いた人と別の 2 人が条の字に当てた後で、一覧を見ていない読み手が挙げた差と突き合わせるため（議題 173 の条件 (10)）。

## How

統合 57dc47 が、3 体の報告を一覧の 5 稿（60 項）に当てて書いた。

## Constraints

突き合わせた相手は一覧の 5 稿で、main の一覧はその後の稿。

## Change impact

docs_mirror の Check（98・108）。中身は機械で照らさない。

## Audience-specific notes

次の版の一覧を書く人は、同じ問いを、書き終えて 2 人が当てた後に 1 回だけ回す。
