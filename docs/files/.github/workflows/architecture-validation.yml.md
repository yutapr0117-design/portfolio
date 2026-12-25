---
file: .github/workflows/architecture-validation.yml
audience: ai, human (新卒), 監査人, 採用担当, 学術研究者, 第三者全般
last-updated: 2026-11-02
canonical-ref: .github/scripts/check_repository_consistency.py
---

# .github/workflows/architecture-validation.yml

## What

main / PR 用の **メイン CI workflow**。CSP 検査 / AIO 検査 / JSON-LD 検査 / Trusted Types 検査 / version 整合 / lint:js / ESLint / Stylelint / repository consistency (Check 1-99) / binary metadata 検査 / CSP inline handler 監査の 30 step を含む。

## Why

push / pull_request で全 invariant を pre-merge 検証する **non-destructive** workflow (本番書き込みなし)。

## How (usage)

```
GitHub Actions
  ├─ on: push to main / pull_request to main
  └─ job: validate-level-constraints
       └─ setup-node@v6 (Node 24 pin) + npm ci
       └─ 30 step (CSP / AIO / JSON-LD / Stylelint / ESLint / Check 1-99 / 等)
       └─ exit 0 = mergeable
```

## Constraints

- **Check 23**: YAML 構文 valid
- **Check 55**: bash globstar 有効化 (js/**/*.js を全 leaf に展開)
- **Check 67**: top-level permissions: read 明示
- **Check 486**: `grep -q X F || echo ::warning` 型の advisory がいまの tree で一致する（2026-11-02 まで Trusted Types 検査が main.js へ移った policy を index.html に探し、5 か月すべての run で誤報していた。policy は Check 43c が守る）。inline handler audit は記録済みの font `onload` を数えず、新しい handler のときだけ鳴る
- **Check 488**: job が `timeout-minutes` を持つ（15 分・実測は最大 82 秒）

## Change impact

- step 追加/削除 → CI 時間と検出能力に影響
- node-version pin 変更 → 全 workflow と package.json engines.node 同期

## Audience-specific notes

### For AI agents
- 役割タグ: `main-ci`, `non-destructive`, `30-steps`

### For human engineers (新卒レベル)
- ここが落ちる = merge できない
- 大半は `check_repository_consistency.py` の Check N: ERROR を確認

### For third parties
- AI 実装に安全に委任する CI 多層防御の実装例

### 飛ばす条件（議題 172・2026-12-25）
- head の branch が `codex/` か `acd17/` で始まる PR では、この job を回さない。個別の PR は merge せず、束の PR で回す。main への push と、ほかの全部の branch では回る。
- GitHub の画面は skip を成功と扱う。**個別の PR を画面から直接 merge しない**（`safe_merge.py` は、この 2 つの頭の PR を check の色を見ずに断る）。
- 個別の PR を開いた AI は、自分の誤りを CI から知らされない。束を作る時に見つかる。
- 試案の dir の外を触る個別の PR は、別の名の branch へ載せ直し、CI を回してから入れる。
