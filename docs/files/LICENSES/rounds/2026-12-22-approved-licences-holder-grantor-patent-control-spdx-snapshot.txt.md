---
file: LICENSES/rounds/2026-12-22-approved-licences-holder-grantor-patent-control-spdx-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-22
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-22-approved-licences-holder-grantor-patent-control-spdx-snapshot.txt

## What

SPDX が保持する OSI 承認済み 56 本のうち、著作権の側を *copyright holder*、特許の側を *owned or controlled* と言い分ける本文は 5 本ある（GPL-3.0 の 3 本・RPL-1.5・MulanPSL-2.0）。GPL-3.0 は *contributor* を、RPL-1.5 は *Licensor* を、定めの無い *copyright holder* で定める。特許の *control* を定めるのは GPL-3.0 の 3 本だけである。GPL-3.0・RPL-1.5・MulanPSL-2.0 の 6 行を byte のまま写した。

## Why

§1.572 は、承認済みの本文の多くが *copyright holder* を免責や通知の文で使う、と記録した。この file は、定めの無い holder で許諾する者そのものを定める本文と、ACD の 1.6 草案（§1.6 の *holds*・§1.7 の *owns or controls*）と同じ語の分け方をする本文を数える（`review-readings-11.md` §1.573・against-2 #342 の逆側）。

## How

`2026-12-22-approved-licences-copyright-holder-owner-spdx-snapshot.txt` と同じ byte（commit cc4fe1ac・2026-12-22 に `gh api` で取得）に、スクリプトを当てた（モデルを通さない・曲がった引用符は直線として読む）。

## Constraints

数えは語の在否で、条の効果の読みではない。GPL-3.0 と RPL-1.5 の holder は「誰が許諾するか」を決める語で、ACD の *holds* は「何が渡るか」を決める語なので、重さは同じではない。SPDX の LGPL-3.0 の本文は GPL-3.0 の本文を含むので、数えが重なる。56 本は承認済みの全部ではない。

## Change impact

against-2 #342 の逆側に、この型と数を書くときは、この file を当てる。

## Audience-specific notes

- **監査人**: RPL-1.5 の *control* の定めは "You" の中の法人についてで、特許の請求項についてではない（表の P は 0）。
