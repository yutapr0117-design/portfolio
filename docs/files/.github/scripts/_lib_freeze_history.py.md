---
file: .github/scripts/_lib_freeze_history.py
audience: ai, 監査人
last-updated: 2026-12-25
canonical-ref: LICENSE（適用の履歴の段）/ .github/scripts/prepare_version_freeze.py
---

# .github/scripts/_lib_freeze_history.py

## What

LICENSE の適用の履歴の段が引く「撤回できない」の条を、版ごとに凍結した本文から導いて組む（例: `§2.2 of ACD-1.0, ACD-1.3 and ACD-1.4; §7.1 of ACD-1.5`）。

## Why

確定の道具は、この括弧を `(§2.2 of each)` に均していた。ACD-1.5 からは撤回不能の条が §7.1 で、§2.2 は許諾の条なので、1.5 が履歴に入った 1.6 の確定の日（2026-12-25）に偽になった。その日は統合が手で直した。

## How

`irrevocable_clause` は、条の頭の文（*This Dedication is irrevocable* / *is made irrevocably* / *The Dedicator irrevocably makes this Dedication*）がちょうど 1 か所在ることを求める。`recite` は、履歴の段が *Everything* の前で名指す版を全部読み、条ごとにまとめ直す。

## Constraints

頭の文の言い回しが変わると、黙って前の番号を使わずに止まる。段の括弧のほかの字は変えない。

## Change impact

`prepare_version_freeze.py` が確定のときに呼ぶ。自己検査は Check 489 の表が回す。

## Audience-specific notes

- **AI**: 止まったら、凍結した本文の条を読んで `HEAD` に言い回しを足す。番号を手で書かない。
- **監査人**: 引く番号は、各版の `LICENSES/ACD-N.M.txt` の条の頭で確かめられる。
