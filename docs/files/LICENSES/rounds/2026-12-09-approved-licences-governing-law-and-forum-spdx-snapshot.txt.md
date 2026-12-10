---
file: LICENSES/rounds/2026-12-09-approved-licences-governing-law-and-forum-spdx-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-09
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-09-approved-licences-governing-law-and-forum-spdx-snapshot.txt

## What

SPDX が保持する OSI 承認済み 56 本で、準拠法と法廷地の文を型ごとに数えた。定め無し 37、固定の州・国 11、ライセンサーに結ぶ 6、被告に結ぶ 2（MPL-2.0・OSET-PL-2.1）、仲裁 1、裁判所を名指す文 13。EPL-1.0・MPL-2.0・OSL-3.0・EUPL-1.2・CeCILL-2.1 の行を byte のまま写した。

## Why

1.6 草案の議題 109 は台帳 LH-17（9.3 が準拠法も法廷地も定めない）を「変えない（政策で残す）」とする案を扱う。承認済みの文がどう扱うかを、数を便だけに置かずに確かめられる形で残す。理事会の 2023-03 の付言（準拠法の条は必要とも望ましいとも考えない）は `2022-04-license-review-open-logistics-license-observed-15of15.txt` の 326 行目（against-2 #254）に在り、ここでは繰り返さない。

## How

12-06 に `gh api` で取った 56 本の byte（`2026-12-06-approved-licences-burden-made-available-registration-spdx-snapshot.txt` と同じ）に、スクリプトを当てた（モデルを通さない）。

## Constraints

数えは型の在否で、条の効果の読みではない。承認済みでも 19 本が準拠法を選ぶので、選ばないことは要件ではなく選びである。後継版が固定の地を外した理由は、この数えでは分からない。56 本は承認済みの全部ではない。

## Change impact

議題 109 の LH-17 を「残る（政策で残す）」にする行の根拠は、この file と against-2 #254 で確かめる。

## Audience-specific notes

- **監査人**: EPL は 1.0（ニューヨーク）から 2.0（定め無し）へ、MPL は 1.1（カリフォルニア）から 2.0（被告の地）へ、後継版で固定の地を外した。
