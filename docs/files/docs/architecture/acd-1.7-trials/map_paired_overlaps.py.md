---
file: docs/architecture/acd-1.7-trials/map_paired_overlaps.py
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-25
canonical-ref: docs/architecture/acd-1.7-trials/README.md / docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md
---

# docs/architecture/acd-1.7-trials/map_paired_overlaps.py

## What

ACD 1.7 MX17-108｜二重に数えた短縮と同じ原文を奪い合う編集を区別する。OpenAI Codex 作成。議題137の未採用資料。本文、凍結版、GATE-PIN、提出資料を変更しない。

## Why

例えばMX17-008Bは§5.6の一文を落とすが、020Bはその文を書き換える。単独の語数差を足すと二重に計上する。

## How

試案のディレクトリで `python3 -I -B map_paired_overlaps.py` を実行する。同じ位置・同じ変更先をまとめ、異なる操作の重なる区間を別行で出す。引数で比較対象を限定できる。

準備した105件では210操作、固有204、同一操作の組6、異なる操作の重なり32組。別集計との一致と、隣接区間・別の条・同区間別案を検査した。

## Constraints

発議9後の5,198語版を読む場合は署名文の差だけをメモリ内で戻し、両版の本文を検算する。出力は5,197語版の再現に限定する。未知の本文では停止する。

件数は入力依存。位置は空白をそろえた試案で調べる。別の場所でも意味が衝突し得るため、重なりなしを併用の許可とはしない。

## Change impact

試案を読むための補助資料。採否や法的効果は判断しない。

## Audience-specific notes

- 起草者は文言と事例を対照する。
- 監査人は対象の版と入力範囲を確認する。
