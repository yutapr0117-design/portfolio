---
file: LICENSES/rounds/2026-12-22-approved-licences-reasonable-standard-spdx-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-22
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-22-approved-licences-reasonable-standard-spdx-snapshot.txt

## What

SPDX が保持する OSI 承認済み 141 本で、語 reasonable / reasonably の使い方を数えた。使う本は 65、出現は 221。受け手（配布者・寄与者を含む）の義務や条件の程度に使う R が 50 本・135 回、許諾や範囲や読みの基準に使う S が 16 本・17 回、許諾者・権利者・裁判所・steward の側の L が 40 本・69 回（1 本が複数の型を持つ）。Sleepycat・LPPL-1.3c・MPL-1.0・GPL-2.0・Apache-2.0・GPL-3.0・EUPL-1.1 の行と、比べのための EUPL-1.0（承認の一覧に無い）の行を byte のまま置いた。

## Why

`ACD-1.0.review-readings-11.md` §1.577 は、決める側が reasonable をどう扱ったかを読む。1.6 草案は §2.3(a) と §10.2 で reasonable を使うので、承認された本文がこの語をどの役で使うかを全数で数えた。

## How

2026-12-22 15:36〜15:37 UTC に `gh api` で、SPDX の license-list-data の main（head 8ef412df・2026-12-16）から 141 本を取った。承認の一覧は同じ commit の json/licenses.json。数えはスクリプトで、モデルを通さない。

## Constraints

R / S / L の振り分けは、我々が書いた語の規則（写しの counts の頭に全部書いた）による読みの補助で、法的な読みではない。S と L に当たらない出現は全部 R に入る。SPDX の本文は写しで、steward の file そのものではない。

## Change impact

§1.577 の数と、ACD の 2 か所が S の型に入るという読みは、この file で確かめる。

## Audience-specific notes

- **監査人**: 承認済みの Sleepycat は、BlackBox の審査で Piana 氏が問うた "reasonable conditions" と同じ句を持つ（9 行目）。EUPL-1.0 の新版の条は "so far this is required and reasonable." で終わり、承認された 1.1 は "without reducing the scope of the rights granted by the Licence" を足している。
