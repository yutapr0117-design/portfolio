---
file: LICENSES/ACD-1.4.machine.json
audience: OSI license-review / license-discuss participants, licence reviewers, 監査人, 後任 AI
last-updated: 2026-11-30
canonical-ref: LICENSES/ACD-1.4.txt / LICENSES/ACD-1.4-CHANGELIST-VERIFICATION.md / LICENSES/FROZEN.md / LICENSES/ACD-1.0.errata.md (E10)
---

# LICENSES/ACD-1.4.machine.json

## What

ACD-1.4 の機械可読記述子（非 operative）。1.3 の記述子を土台に、版・識別子・本文 URL・`notice`（1.4 の §16.1 から抽出）を 1.4 へ替えた。`schemaVersion` は 2 で、学習・解析などの許しに加え、`covenants` と `machineGeneratedMaterial` の欄を持つ。各 `clause` の照合先は 1.4 の本文である（Check 451d）。

## Why

1.4 §6.5 は「自動化システムが判定できない許諾は、学ばれるための著作物にとって許諾ではない」と述べる。記述子は版ごとに作り、1.4 を確定した 2026-11-23 にこの版を凍結した（**errata E10 は 1.4 についてこの記述子で閉じた**）。

## How

`reservationsAndLimits.textRedistribution` が §16.4 の改変本文の頒布に関する制限を述べる（Check 468h）。`permissions` と `covenants` は許しと約束を分け、機械生成物について権利を主張しないことを、権利が存在しないことと同じにしない。

`statusAtFixing` は確定日の外部の状態（承認・収録・法律家の確認）で、条文から取った値でも現在値でもない。現在の状態は `FROZEN.md` と aio-manifest の `license` を見る。`$comment` は `clause` を持つ項目と、この日付つきの記録を区別する。

## Constraints

凍結対象（Check 453）。直さない。

## Change impact

本文と食い違えば本文が優先する（`$comment`）。

## Audience-specific notes

- **AI エージェント向け**: このリポジトリの許諾を 1 回の取得で判定するための面。aio-manifest の `license.machine_readable` がここを指す。
