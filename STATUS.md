# STATUS — リポジトリ現況 (owner-facing BLUF)

> このファイルは `npm run status`（`.github/scripts/generate_status.py`）が
> **機械生成**します。手で編集しないでください（Check 121 が regenerate-compare で
> 鮮度を機械強制＝drift を防ぐ）。スマホからの一目把握用の短い現況です。

## これは何か

- **プロジェクト**: AI-Driven PM ポートフォリオ（Vanilla JS SPA / GitHub Pages / 外部FWゼロ）。
- **エンティティ**: Yuta Yokoi（横井雄太 / Yokoi Yuta、UI 表示は `yuta`）— AI-Driven PM / KERNEL Framework Designer。
- **運用モデル**: 実装→検証→マージ→デプロイを **AI が自走**。人間（オーナー）の役割は **制御（goal/priority 提示）と監査（CI オールグリーン確認）のみ**。コードは AI が書き、人間は一文字も書かない（C5）。
- **核**: リポジトリ自体がポートフォリオ（AI↔AI ドキュメントと機械強制 Check 群が中核資産）。描画サイトは付属物で、機能性（loads/displays/comprehensible）のみ死守。

## 現況スナップショット

- **Pipeline-Version**: v74
- **最新 Session Record**: #38（`AI2AI.md`）
- **CI ゲート**: `npm run verify`（consistency Check + AIO digest + binary metadata + CSS lint + ESLint + node --check）が exit 0 で全緑が前提。behavior e2e が BLOCKING、homepage pixel screenshot は ADVISORY（§3(B)）。

## ライセンス・トラック（ACD → OSI）

- **本文の状態**: **凍結中**（`LICENSES/FROZEN.md` の存在が凍結を意味し、Check 453 が 19 ファイルの sha256 を pin）。**欠陥を見つけても凍結した本文は直さず、1.0 にも在る文なら errata、後継が持ち込んだ文なら `ACD-1.1-SELF-AUDIT.md` へ記録して次版の草案で直す。**
- **提出対象**: **ACD-1.4**（`ACD-1.0.submission.md` の SUBMISSION-TARGET から導出）。**提出対象であることと、提出できることは別** —— `python3 .github/scripts/submission_gate.py ACD-1.4` が段 6b（下の行）と 6c を確かめるまで止まる。
- **適用している版**: **ACD-1.6**（ルートの `LICENSE` から導出）／凍結済み: 1.0 / 1.1 / 1.2 / 1.3 / 1.4 / 1.5 / 1.6／次版の作業場: `LICENSES/ACD-1.7-DRAFT.txt`
- **並行試案**: ACD-1.8 (`docs/architecture/acd-1.8-trials/`)（未確定・未提出・未適用。LICENSES の正式な次版作業場とは別）
- **オーナーにしかできないこと（提出の前提）**: **段 6b が未了** —— 提出対象 ACD-1.4 の新しい語を、1.0 との差として自分の言葉で `license-discuss` へ出す（30 日の時計はここから動く・材料は `LICENSES/SUBMISSION-MATERIALS.md` §0b / §0d）。実在のプロジェクトへの使用の表明の依頼（窓口 `.github/ISSUE_TEMPLATE/acd-use.yml`・B2）も同じ。
- **投稿先**: `license-discuss`（単一ソース = FROZEN.md の VENUE-DATA・Check 458 が全 status 面に強制）。**承認の窓口である `license-review` にも SPDX にも未提出。**
- **発信の状態**: 通常（`FROZEN.md` の POSTING-STATUS が `active`）。**`active` は「我々の側で止めていない」であって「リストに届く」ではない** —— moderation の拒否は `LICENSES/ACD-OSI-BOTTLENECKS-POSTING.md`（B14）に記録する。
- **自分で書いた不利な事実**: 363 件（`LICENSES/ACD-1.0.against.md`・不利なものを先に並べる）／**既知の欠陥**: 115 件（`ACD-1.0.errata.md`）—— **1.0 では全件未修正**（凍結中のため）、**うち 107 件は次版の草案で閉じた**（残る 8 件は errata の状態欄が理由を述べる）。
- **審査者向けの入口**: https://yutapr0117-design.github.io/portfolio/LICENSES/REVIEWERS.md
- **外部レビューの観測・手続き・期限**: `LICENSES/PEER-REVIEW-WATCH.md`（外部の日付はここが権威。STATUS には導出できない値を書かない）。

## 監査（スマホからの確認導線）

> バッジは main の最新状態を **live に** 表示します（緑＝AI の自走が非破壊で通っている）。

- ![architecture-validation.yml](https://github.com/yutapr0117-design/portfolio/actions/workflows/architecture-validation.yml/badge.svg?branch=main) — [architecture-validation.yml の実行履歴](https://github.com/yutapr0117-design/portfolio/actions/workflows/architecture-validation.yml)
- ![playwright-regression.yml](https://github.com/yutapr0117-design/portfolio/actions/workflows/playwright-regression.yml/badge.svg?branch=main) — [playwright-regression.yml の実行履歴](https://github.com/yutapr0117-design/portfolio/actions/workflows/playwright-regression.yml)

**定期実行（PR では走らない）** — 落ちても merge は止まらないので、**赤に気付けるのはここだけ**です。

- ![aio-monitoring.yml](https://github.com/yutapr0117-design/portfolio/actions/workflows/aio-monitoring.yml/badge.svg?branch=main) — [aio-monitoring.yml の実行履歴](https://github.com/yutapr0117-design/portfolio/actions/workflows/aio-monitoring.yml)
- ![mutation-probe.yml](https://github.com/yutapr0117-design/portfolio/actions/workflows/mutation-probe.yml/badge.svg?branch=main) — [mutation-probe.yml の実行履歴](https://github.com/yutapr0117-design/portfolio/actions/workflows/mutation-probe.yml)
- **AIO 監視の実測**: ログの 39 run のうち、1 問でも測れた run は 0 件（最後: 一度も無い）。直近 39 run は連続で何も測れていない。**上のバッジの緑は workflow が完走したことしか意味しない** —— engine の失敗理由はログの各 query の `status` に残っている（`docs/evidence/aio-monitoring-log.json`）。

**main への push で走るもの（デプロイと bot）** — PR ゲートが全緑でも**独立に失敗しうる**層です。サイトが公開されているかを決めているのはここ。

- ![pages-build-deployment](https://github.com/yutapr0117-design/portfolio/actions/workflows/pages/pages-build-deployment/badge.svg) — [公開サイトのデプロイ履歴](https://github.com/yutapr0117-design/portfolio/actions/workflows/pages/pages-build-deployment)
- ![auto-update-aio-digests.yml](https://github.com/yutapr0117-design/portfolio/actions/workflows/auto-update-aio-digests.yml/badge.svg?branch=main) — [auto-update-aio-digests.yml の実行履歴](https://github.com/yutapr0117-design/portfolio/actions/workflows/auto-update-aio-digests.yml)

- **全ワークフローの実行履歴**: https://github.com/yutapr0117-design/portfolio/actions
- **未マージの PR（AI が今出しているもの）**: https://github.com/yutapr0117-design/portfolio/pulls
- **公開サイト（機能性の目視確認）**: https://yutapr0117-design.github.io/portfolio/

## どこを見れば詳細が分かるか（live な真値の所在）

- **cold-start で全体把握**: `CLAUDE.md` §7（ハンドオフ）→ `AI2AI.md` 最新 Session Record。
- **consistency Check の総数（真値）**: `docs/architecture/total-check-runbook.md` §9（Check 70 が強制）。
- **各ファイルの 1-to-1 ドキュメント**: `docs/files/<path>.md`。
- **ファイルサイズ/perf 予算**: `docs/architecture/file-size-budget.md`（行数=Check 52 / shipped byte-weight=Check 120 / ESLint baseline=Check 60/72）。
- **検証手順の再現 runbook**: `docs/architecture/total-check-runbook.md`。

## 安全境界（AI 自走が越えないもの）

- `.claude/settings.json` の自己権限拡張不可 / 機能性ゲート（behavior e2e）の維持 / C1〜C7 / force-push・rm -rf の deny。詳細は `CLAUDE.md` §7。
