---
file: LICENSES/rounds/2026-12-09-approved-licences-derived-definition-patent-reach-spdx-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-09
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-09-approved-licences-derived-definition-patent-reach-spdx-snapshot.txt

## What

SPDX が保持する OSI 承認済み 56 本で、"derived from" の語（17 本）、派生を定義する文（12 本）、派生を著作権法に結ぶ文（6 本）、独立の実装を名指す語（0 本）をスクリプトで数えた。OSL-3.0 の 1(b) と 2（特許の許諾が Derivative Works へ伸びる）、Apache-2.0 の Derivative Works の定義、UPL-1.0 の特許と Larger Works の行を byte のまま写した。

## Why

1.6 草案の議題 105 は台帳 LH-95（2.3 の "anything derived from it" に定義が無く、文書が教える方法を新しく書いた実装が派生に当たらないと論じられる）を扱う。承認済みの文が派生をどう測り、特許の許諾が派生へ伸びるかを数えた。

## How

12-06 に `gh api` で取った 56 本の byte（`2026-12-06-approved-licences-burden-made-available-registration-spdx-snapshot.txt` と同じ）に、スクリプトを当てた（モデルを通さない）。

## Constraints

56 本は承認済みの全部ではない。数えは語と文の型の在否で、条の効果の読みではない。派生をどう定義するか（著作の行為で測るか、教えた方法の実装まで含めるか）は政策で、この数えでは決まらない。

## Change impact

議題 105 の LH-95 の前例の欄は、この file で確かめる。起草者の説明（Rosen 氏・2002）は `2002-11-to-12-license-discuss-mpl-patent-grants-on-derivatives-observed.txt` に在る。

## Audience-specific notes

- **監査人**: OSL-3.0・AFL-3.0・NPOSL-3.0 だけが特許の許諾を Derivative Works へ伸ばし、請求項を「渡したままの Original Work に具現されたもの」に絞る。ACD 2.3(a) の "caused by subject matter in the Work" に最も近い型。
