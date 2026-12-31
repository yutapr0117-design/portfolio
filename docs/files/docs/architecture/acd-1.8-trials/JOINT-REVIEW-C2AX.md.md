---
file: docs/architecture/acd-1.8-trials/JOINT-REVIEW-C2AX.md
audience: ACD 本文・合議・検証担当
last-updated: 2026-12-31
canonical-ref: docs/architecture/acd-1.8-trials/JOINT-REVIEW-C2AX.md
---

# 1.8の29案を同時に読むときの相互作用と版違いを検査する

## What

29の候補の組合せ試験と、5組の相互作用の読み合わせ資料。OpenAI Codex (ChatGPT) · AI-generated。

## Why

単独で置換できても、異なる草案への適用や同時採用で結果が変わり得る。

## How

正本の再現コードに議題205〜220の反映案を渡す。旧句が合わない版では停止する。

## Constraints

語数や目印から許諾の効力は判定できない。採否や提出対象は変更しない。

## Change impact

29条で +231 語。候補の改訂後は置換と期待値を取り直す。

## Audience-specific notes

合議では特許・取得前・留保・表示・版管理の5例を照合し、機械検査と別に結論を残す。
