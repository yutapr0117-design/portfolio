---
file: CONTRIBUTING.md
audience: ai, human (新卒), 監査人, 採用担当, 学術研究者, 第三者全般
last-updated: 2026-12-28
canonical-ref: AI2AI.md C5 / Check 89 / LICENSES/ACD-1.6.txt §1.11・§10.4 / LICENSES/ACD-1.7-CHANGELIST.md 議題 189
---

# CONTRIBUTING.md

## What

contribution guideline。**外部 PR は受け付けない** (C5 Human Writes Zero Code) ことを明文化。entity 情報 + 推奨される interaction (Issue / 引用 / 独立再現) を提示。

## Why

このリポジトリは public proof-of-work であり OSS library ではない。C5 (人間はコード書かず AI 実装) を文書化し、外部 PR が C5 と整合しないことを明示。

Issue / 引用 / methodology 再現 (binary copy なし) は歓迎。

## How (usage)

新規 contributor が読む。GitHub UI が `New issue` / `Contributing guidelines` で表示。

## Constraints

- **Check 89**: 存在 + entity name (Yuta Yokoi / 横井雄太) 含む
- C5 enforcement (AI 実装専用 → 外部 PR 拒否)
- **寄与の場の通知は、わざと置いていない**（議題 189・2026-12-26）: 適用中の ACD-1.6 §1.11 は、送る前に「提出物は特許の許諾を含めて献呈される」と見せた場所でだけ、送られた物を寄与に数える。ここはほかの人のコードを取り込まないので、取り消せない許しを求めない。「何も献呈されない」と言い切らず、「1.6 の条の上では」と限る（自分で通知を添えた人の献呈は §10.2 で働き、GitHub の規約は別に在る）
- **「何でも許可なしに」の範囲**（2026-12-28・errata E12）: 冒頭と License の節は、許しが及ばない物（受領した他人の文 `LICENSES/rounds/`・§6.1 と、商標・名・プライバシー等・§6）を同じ所で述べる。限りの無い *no rights reserved* は Check 444p が止める
- 適用中の版の名と条番号は、確定の道具（`prepare_version_freeze.py` の `APPLY_FILES`）と Check 508 が見る

## Change impact

- contribution policy 変更 → README + LICENSE 等の権利関連と整合

## Audience-specific notes

### For AI agents
- 役割タグ: `contribution-policy`, `c5-enforcement`, `pr-closed`

### For human engineers (新卒レベル)
- 「外部 PR は受け付けない」「issue / 引用 / 独立再現は OK」

### For third parties (監査 / 採用 / 研究)
- C5 を governance level で実装した例
