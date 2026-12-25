---
file: docs/architecture/acd-1.7-trials/check_dp17.py
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-25
canonical-ref: docs/architecture/acd-1.7-trials/README.md / LICENSES/ACD-1.6-CHANGELIST-4.md (議題 137)
---

# docs/architecture/acd-1.7-trials/check_dp17.py

## What

二版の引用、行範囲、反例の置換と復元を照合し、次の案で再読する箇所を列挙する。

## Why

1.6草案と1.7試案の差を読み直す。本文の語数を保ったまま読みが変わる例を、採否の検討時に見落とさないための資料。

## How

`python3 -I -B check_dp17.py --self-test` で記録を照合。個別の資料は1件から読める。全件を確認するには `--expect N` を付ける。将来の案は `--candidate PATH` で別に渡し、基準の二版には `--draft` と `--trial` で記録の版を渡せる。

ローカルで20条47件の引用、行範囲、条の語数差、同語数の反例と復元を確認。自己検査は両文併存、引用重複、併読先だけの変更を含む8状態を区別した。記録は別PR。法的な結論は返さない。

OpenAI Codex 作成。議題137・157の未採用資料。法的な同等性やOSIの判断を示さない。

## Constraints

OpenAI Codex 作成。議題137・157の未採用資料。法的な同等性やOSIの判断を示さない。 凍結版、草案、GATE-PIN、提出資料は変更しない。外向きの文書から参照しない。

## Change impact

起草作業の比較用。参照する条文の字が動いたら改めて二つの場面を読む。本文への自動反映はない。

## Audience-specific notes

- 起草者は事例の違いが結論を変えるかを確認する。
- 検査担当は文字列の一致と意味の判断を区別する。
