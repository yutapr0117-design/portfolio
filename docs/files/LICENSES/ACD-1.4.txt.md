---
file: LICENSES/ACD-1.4.txt
audience: OSI license-review / license-discuss participants, licence reviewers, 監査人, 後任 AI
last-updated: 2027-01-01
canonical-ref: LICENSES/ACD-1.4.txt / LICENSES/FROZEN.md / LICENSE
---

# LICENSES/ACD-1.4.txt

## What

**ACD-1.4 の確定テキスト。凍結日は 2026-11-23。** この版は現在の提出対象として保持されているが、現在の適用版ではない。現在の適用版はルート `LICENSE` が示す ACD-1.6、1.7 は gate reading のため固定中で、次版の trial 作業場は `docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt` である。本文の SHA-256 は `LICENSES/FROZEN.md` に公開される。

## Why

ライセンスの解釈について複数の人が同じ文言を参照できるよう、版ごとに確定した本文を保存する。1.3 からの変更点は `LICENSES/ACD-1.4-CHANGELIST.md` にある。

## How

ファイル冒頭の説明と、区切り線の後のライセンス本文を区別する。適用中の版はルートの `LICENSE`、凍結日以後の状況は `LICENSES/FROZEN.md` で確認する。

## Constraints

- **本文は 1 byte も変えない**（`FROZEN.md` の FREEZE-DATA に sha256 で pin・Check 453）。欠陥は現在の trial 作業場 `docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt` で検討し、対象版の errata または known-limits に版と条番号を記録する。
- 引用時は 1.4 と条番号を併記する。凍結したファイルをダウンロードした場合は、公開されている SHA-256 と照合できる。
- 純 ASCII。

## Change impact

- 1.4 の条番号は 1.3 を引き継ぐ。旧版を引用するときはその版の本文を開く。現在の適用版・提出対象・次版の作業場は、この mirror ではなく `LICENSE`、`ACD-1.0.submission.md`、`FROZEN.md` の各正本で確認する。
- 機械可読記述子は `LICENSES/ACD-1.4.machine.json`（Check 451d / 468h）、SPDX 提出用の XML は `ACD-1.4.spdx.xml`（Check 445）。許諾内容は 1.4 の英語正文で確かめる。

## Audience-specific notes

- **審査者向け**: `license-discuss` で議論の対象として投稿したのは 1.0（凍結のまま）。現在の適用版は 1.6、提出対象は `ACD-1.0.submission.md` の SUBMISSION-TARGET が示す 1.4、1.7 は gate reading のため固定中、次版の trial 作業場は `docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt` である。1.4 の 1.0 との差はまだ `license-discuss` に出していない（段 6b）。この mirror の 1.4 固有の説明は 2026-11-23 の凍結時点の記録として読み、1.7 の gate 状態と 1.8 trial の未確定性を含む現在の状態は `LICENSE`、`LICENSES/FROZEN.md`、`STATUS.md` で照合する。
