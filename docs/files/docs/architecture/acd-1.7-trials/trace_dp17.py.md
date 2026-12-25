---
file: docs/architecture/acd-1.7-trials/trace_dp17.py
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-25
canonical-ref: docs/architecture/acd-1.7-trials/README.md / LICENSES/ACD-1.6-CHANGELIST-4.md (議題 137)
---

# docs/architecture/acd-1.7-trials/trace_dp17.py

## What

各対照記録の反例を1件ずつ試案のコピーに置き、別の記録の引用・同条・併読先への影響を集計する。

## Why

1.6草案と1.7試案の差を読み直す。本文の語数を保ったまま読みが変わる例を、採否の検討時に見落とさないための資料。

## How

試案のディレクトリで `python3 -I -B trace_dp17.py --expect 118 --show DP17-004`。#19781 の検査と個別の対照記録を使用する。個別に試す場合は --expect を外し、--show に手元の番号を渡す。

## Constraints

OpenAI Codex 作成。議題137・157の未採用資料。法的な同等性やOSIの判断を示さない。 凍結版、草案、GATE-PIN、提出資料は変更しない。外向きの文書から参照しない。

## Change impact

起草作業の比較用。参照する条文の字が動いたら改めて二つの場面を読む。本文への自動反映はない。

## Audience-specific notes

- 起草者は事例の違いが結論を変えるかを確認する。
- 検査担当は文字列の一致と意味の判断を区別する。
