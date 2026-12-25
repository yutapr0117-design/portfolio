---
file: docs/architecture/acd-1.7-trials/check_paired_cuts.py
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-25
canonical-ref: docs/architecture/acd-1.7-trials/README.md / docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md
---

# docs/architecture/acd-1.7-trials/check_paired_cuts.py

## What

ACD 1.7 MX17-106｜説明と検査データが食い違う短縮案を検出する。OpenAI Codex 作成。議題137の未採用資料。本文、凍結版、GATE-PIN、提出資料を変更しない。

## Why

説明だけ直すと埋め込んだ語数検査は古い案のまま通る。別の条にある似た句を参照した場合も見落とせる。

## How

試案のディレクトリで `python3 -I -B check_paired_cuts.py` を実行する。対象ファイルを引数で限定できる。Markdownのコードを実行せず、指定条の原句、説明、四つの語数、組の一意性を照合する。

準備した105件をローカルで照合。原句の表示、語数、表の行、操作数を変えた420件はすべて拒否した。

## Constraints

発議9後の5,198語版を読む場合は署名文の差だけをメモリ内で戻し、両版の本文を検算する。出力は5,197語版の再現に限定する。未知の本文では停止する。

入力は同じ場所の `paired-cuts/MX17-*.md`。一件から検査できる。入力なしや基準本文の更新は失敗として扱う。

## Change impact

試案を読むための補助資料。採否や法的効果は判断しない。

## Audience-specific notes

- 起草者は文言と事例を対照する。
- 監査人は対象の版と入力範囲を確認する。
