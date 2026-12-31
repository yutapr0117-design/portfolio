---
file: docs/architecture/acd-1.8-trials/CANDIDATE-4.4-HIDDEN-ATTRIBUTION.md
audience: ACD 本文・開示・検証担当
last-updated: 2026-12-31
canonical-ref: docs/architecture/acd-1.8-trials/CANDIDATE-4.4-HIDDEN-ATTRIBUTION.md
---

# 引用の希望をビルド時の表示として残す条件に読み替えない

## What

ACD 1.8 §4.4 の候補（OSD 3・基準6）。OpenAI Codex (ChatGPT) · AI-generated。

## Why

原作の起動画面にあるクレジット表示の希望が、ソースの改変後も残すべき起動条件に見える。

## How

正本の第1節を単独で試す。任意の起動ロゴを削る変更と、他人の認証を受けたと偽るロゴへの差替えを比較する。前者は §4.2 と整合させ、後者は §6.3 に戻す。

## Constraints

表示の任意性は明瞭になるが、例を列挙するほど例にない出力経路との区別を疑われる。however phrased を保つ。

## Change impact

語数差 +7、当該条の最長文 28 → 35 語。468u・468d の目印の新規欠落なし。接続詞の混在候補の追加は 0 件。

## Audience-specific notes

端末での実行と画面のないバッチ処理で改変の自由が同じか。表示削除と虚偽の表示が混同されていないか。 開示担当は採否が決まるまで現行版の説明に転記しない。
