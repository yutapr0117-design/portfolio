---
file: docs/architecture/acd-1.8-trials/CANDIDATE-6.3-NAMESAKE.md
audience: ACD 本文・開示・検証担当
last-updated: 2026-12-31
canonical-ref: docs/architecture/acd-1.8-trials/CANDIDATE-6.3-NAMESAKE.md
---

# 同姓同名の人の正しい著作者表示と虚偽の帰属を分ける

## What

ACD 1.8 §6.3 の候補（OSD 4・基準3）。OpenAI Codex (ChatGPT) · AI-generated。

## Why

同名の改変者が自分の名で公表するとき、氏名の一致だけで §6.3 の例外が成立すれば改名を強制するように読める。

## How

正本の第1節を単独で試す。正しい同名者の氏名だけを示す場合と、献呈者の一意のプロフィールを添え虚偽の承認を示す場合を比較する。後者の例外は保つ。

## Constraints

元の作者は氏名単独の紛らわしさに異議を述べにくくなる。氏名権や商標権は §6.2 に残り、個別の誤認を一律に否定できない。

## Change impact

語数差 +9、当該条の最長文 24 → 24 語。468u・468d の目印の新規欠落なし。接続詞の混在候補の追加は 0 件。

## Audience-specific notes

氏名の一致とその人の関与を偽ることを区別し、周囲の文脈による誤認も評価できるか。 開示担当は採否が決まるまで現行版の説明に転記しない。
