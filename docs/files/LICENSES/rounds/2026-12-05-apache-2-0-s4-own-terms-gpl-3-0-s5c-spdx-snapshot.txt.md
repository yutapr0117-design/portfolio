---
file: LICENSES/rounds/2026-12-05-apache-2-0-s4-own-terms-gpl-3-0-s5c-spdx-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-05
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-05-apache-2-0-s4-own-terms-gpl-3-0-s5c-spdx-snapshot.txt

## What

SPDX の license-list-data が保持する Apache-2.0 の §4 の冒頭と末段（再頒布する者は、自分の改変に自分の著作権表示を足し、追加の、または別の条件を付けてよい）と、GPL-3.0 の §5 の見出しと §5(c)（改変した著作物の全体を GPL で許諾せよという条件）を、GitHub の API で byte のまま写した。各 file は最後に触った commit で固定した。

## Why

1.6 草案の試作 T221（議題 89 の E）は、10.2 に「受け取った物に付いて来た通知を残すだけでは、自分の物を横に足しても、渡したにすぎない」と足す（fork の root の LICENSE を残した会社は、自分の足し物を献呈しない）。承認済みの Apache-2.0 は、元の著作物の通知を残したまま、自分の改変に別の条件を付けることを §4 で明文で許す。GPL-3.0 §5(c) は逆側の対照で、全体を GPL で許諾する条件を置く（ACD は条件を置かない）。

## How

`gh api` で raw の内容を取った（モデルを通さない）。議題 88 の 7 本の写し・T223 の 16 本の数えと同じ取得である。

## Constraints

SPDX の写しで、steward 自身の file ではない。Apache-2.0 §4 は再頒布する者の改変についての文で、ACD の 10.2 の「適用」の定義と同じ問いに答えるものではない（向きが同じ前例として置く）。

## Change impact

T221 の前例の欄と、議題 89 の採用の一覧の E の行は、この file で確かめる。

## Audience-specific notes

- **監査人**: Apache-2.0 の末段は *"provided Your use, reproduction, and distribution of the Work otherwise complies with the conditions stated in this License"* と続く（同じ 43 行の中）。
