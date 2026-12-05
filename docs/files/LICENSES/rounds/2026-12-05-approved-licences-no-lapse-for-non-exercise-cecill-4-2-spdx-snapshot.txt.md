---
file: LICENSES/rounds/2026-12-05-approved-licences-no-lapse-for-non-exercise-cecill-4-2-spdx-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-05
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-05-approved-licences-no-lapse-for-non-exercise-cecill-4-2-spdx-snapshot.txt

## What

SPDX の license-list-data が保持する OSI 承認済みのライセンス 56 本の本文で、「行使しないことで許諾が失効しない」を言う文を、スクリプトで数えた（*laps*・*failure to exercise / use*・*non-use*・*not exercis*・*abandon*・*forfeit*）。結果は 0。一番近い型の CeCILL-2.1 の 4.2 条（法定の保護期間の全部のあいだ効力を持つ）を、GitHub の API で byte のまま写した。

## Why

1.6 草案の試作 T225（議題 90）は、§2.4 に「行使しないことで失効しない」を足す。インド著作権法 19 条 4 項（30A 条で許諾に準用）は、1 年行使しない譲渡を「別段の定めが無ければ」失効とみなすので、その「別段の定め」を置く案である。前例の有無を、承認済みの本文で確かめた。

## How

`gh api` で raw の内容を取った（モデルを通さない）。数えもスクリプトで、モデルを通していない。CC-BY-4.0 と CC0-1.0 は承認済みではないので、数えに入れていない。

## Constraints

56 本は承認済みの一覧の全部ではない。0 は当てた本文の範囲の 0 である。語の数えは、言い換えた文（たとえば「権利は存続期間のあいだ続く」）を拾わない —— 近い型は CeCILL-2.1 の 4.2 条だけ写した。

## Change impact

T225 の前例の欄と、議題 89 の C（存続期間）の前例の欄は、この file で確かめる。

## Audience-specific notes

- **監査人**: 唯一の当たりは Artistic-2.0 の *forfeit*（無効な指示についての文）で、行使しないことによる失効ではない。
