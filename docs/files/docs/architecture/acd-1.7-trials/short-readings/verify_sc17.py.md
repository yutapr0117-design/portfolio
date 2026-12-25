---
file: docs/architecture/acd-1.7-trials/short-readings/verify_sc17.py
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-25
canonical-ref: docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md / LICENSES/ACD-1.6-CHANGELIST-4.md (議題 137)
---

# docs/architecture/acd-1.7-trials/short-readings/verify_sc17.py

## What

ACD 1.7 SC17-125｜短縮と逆置換、併読先の変化を同じ入力から再計算する。標準ライブラリだけで試案のハッシュ、出典行、語数、逆置換、置換範囲の重複、併読先の変化を検査する。

## Why

個別の語数が合っても、別の短縮で併読先の引用が消えることがある。統合の前にどの案を読み直すべきか。

OpenAI Codex が生成した未採用の比較案。議題137・157の内部検証用。人も法律家も起草していない。採否、法律上の効力、OSIの見解を示さない。

## How

単独では `python3 -I docs/architecture/acd-1.7-trials/short-readings/verify_sc17.py --self-test` で正例と負例を確認できる。比較資料124件をそろえた検証用の木で `--expect 124 --pairs` と `--expect 124 --alternative --pairs` を実行し、再読対象52件と39件を確認。1件だけの指定も検証した。

## Constraints

版の確定、効力の判定、凍結版や草案の変更、申請文への転載は行わない。

## Change impact

内部で比較するための資料。試案の更新後は出典と測定を取り直す。

## Audience-specific notes

- 読み手は文言の一致と効果の一致を分けて評価する。
- 統合担当は議題136の基準で採否を記録する。
