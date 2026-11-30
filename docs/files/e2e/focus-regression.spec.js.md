---
file: e2e/focus-regression.spec.js
audience: ai, human (新卒), 監査人, 採用担当, 学術研究者, 第三者全般
last-updated: 2026-11-30
canonical-ref: playwright.config.cjs / .github/workflows/playwright-regression.yml / js/state.js (updateSilently) / Check 129/130
---

# e2e/focus-regression.spec.js

## What

live-input focus-loss / double-fire 回帰の e2e。quiz 検索 input の typing 中 focus 保持と live filter・notes textarea の typing 中 focus 保持 (focus-loss 回帰)・topbar theme ボタンの 1 クリック 1 段送り (double-fire 回帰) を per-keystroke type() で検証する。

2026-11-02 追加: **初回表示では focus を動かさず、最初の Tab が skip-link に届く**こと（route-focus は実際のルート変更時だけ・同じ test の control で生存を確認）。

2026-11-30 移入: `e2e/navigation-a11y.spec.js` から、再描画を越えた focus の復元の 3 節（再描画で消えるコントロールの focus 復元・押すと自分自身が消えるボタン・サイドバーの focus は再描画を越えて残るか）を題名と中身を変えずに移した（navigation-a11y が Check 52 の advisory の予算 900 行に当たったため・主題がこの file と同じ）。

## Why

State.update の全再描画が高頻度 live-input の focus を奪う class (#258) と data-action 直リスナー併存の二重発火 (#262) を、fill() でなく type() で非 vacuous に機能ゲート化する。

## How (usage)

```
npm run test:e2e
  └─ Playwright + http-server (playwright.config.cjs testDir: ./e2e)
  └─ e2e/*.spec.js は testMatch デフォルト (**/*.spec.js) で自動 discovery
  └─ behavior assertions (screenshot は portfolio.spec.js に残置)
```

## Constraints

- **Check 28**: 全 e2e/*.spec.js に test() のネスト無し
- **Check 111**: networkidle 待ちは screenshot (portfolio.spec.js) 以外で禁止
- **Check 114**: test.only/describe.only 無し (false-green footgun 防止)
- **Check 151**: 全 e2e/*.spec.js 横断で test() title 一意
- **Check 108**: docs/files ミラー 1 対 1 bijection

## Change impact

- test 追加/削除 → CI 時間 + behavior gate カバレッジ + mutation-probe-e2e の対応
- spec ファイル rename → docs/files ミラー同期 (Check 108) + Check 28/111/114/151 の glob 対象

## Audience-specific notes

### For AI agents
- 役割タグ: `e2e-spec`, `behavior-gate`, `focus-regression`
- portfolio.spec.js から 2026-07-07 に肥大化解消 (3,475 行) の一環でテーマ別分割された 1 ファイル

### For human engineers (新卒レベル)
- 新規 e2e は `e2e/<theme>.spec.js` 命名 (testMatch デフォルトが `.spec.js` を要求)
- test title は全 spec 横断で一意にする (Check 151 がブロック)

### For third parties
- AI 実装下での behavior e2e (機能ゲート) の実装例。テーマ別分割で 1 ファイル ≤1,000 行を維持
