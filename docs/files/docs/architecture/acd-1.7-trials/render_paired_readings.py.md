---
file: docs/architecture/acd-1.7-trials/render_paired_readings.py
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-25
canonical-ref: docs/architecture/acd-1.7-trials/README.md / docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md
---

# docs/architecture/acd-1.7-trials/render_paired_readings.py

## What

ACD 1.7 MX17-107｜原文の位置と採否の仮説を隠した四条件の読解用紙を作る。OpenAI Codex 作成。議題137の未採用資料。本文、凍結版、GATE-PIN、提出資料を変更しない。

## Why

短い方がよいという先入観や提案者の解説が読者の答えに混ざる。各条件で回答者がどの語に頼るかを先に聞きたい。

## How

試案のディレクトリで `python3 -I -B render_paired_readings.py paired-cuts/MX17-001.md --seed 6` を実行する。同じ数で `--key` を付けると対応表と検討メモが出る。

準備した105件で各24順、計2,520通りの配置を、節を別の方法で切り出して作った文と照合した。

## Constraints

発議9後の5,198語版を読む場合は署名文の差だけをメモリ内で戻し、両版の本文を検算する。出力は5,197語版の再現に限定する。未知の本文では停止する。

任意の一件を指定。仮説は正解ではない。文の長さは隠せず、相互参照には試案全体の確認が要る。1.6の門の読みには渡さない。

## Change impact

試案を読むための補助資料。採否や法的効果は判断しない。

## Audience-specific notes

- 起草者は文言と事例を対照する。
- 監査人は対象の版と入力範囲を確認する。
