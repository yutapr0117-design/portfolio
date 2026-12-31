---
file: docs/architecture/acd-1.8-trials/CANDIDATE-5.2-RECORD-REMOVAL.md
audience: ACD 本文・開示・検証担当
last-updated: 2026-12-31
canonical-ref: docs/architecture/acd-1.8-trials/CANDIDATE-5.2-RECORD-REMOVAL.md
---

# 虚偽表示の例外で識別情報の削除と改変を同じ基準で扱う

## What

ACD 1.8 §5.2 の候補（OSD 3・4）。OpenAI Codex (ChatGPT) · AI-generated。

## Why

直前は removal と alteration の両方だが、直後の除外は alterations しか挙げない。否定語だけを削ると作者の賛同を偽れる。

## How

正本の第1節を単独で試す。氏名を完全に省く場合と、非承認の表示から否定語だけを削り承認したと示す場合を対照する。§6.3 の単なる帰属省略の保護を後者に広げない。

## Constraints

意図的な切り取りへの対応は明確になるが、普通の短縮で誤解が生じた場合のリスクが増す。帰属表示の義務に変わるなら採らない。

## Change impact

語数差 +3、当該条の最長文 45 → 45 語。468u・468d の目印の新規欠落なし。接続詞の混在候補の追加は 0 件。

## Audience-specific notes

全削除の自由を維持し、結果として具体的な虚偽の表示を作る削除だけが例外になるか。 開示担当は採否が決まるまで現行版の説明に転記しない。
