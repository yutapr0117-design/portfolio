---
file: LICENSES/rounds/2026-12-22-approved-licences-copyright-holder-owner-spdx-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-22
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-22-approved-licences-copyright-holder-owner-spdx-snapshot.txt

## What

SPDX が保持する OSI 承認済み 56 本で、*copyright holder(s)* と *copyright owner(s)* の名詞を数えた。holder は 24 本（MIT・BSD・GPL と LGPL の族・Artistic-2.0・OFL-1.1・UPL-1.0・W3C など）、owner は 3 本（Apache-2.0・ECL-2.0・MulanPSL-2.0 —— MulanPSL は holder も持つ）。名詞を定めるのは Artistic-2.0 の 1 本だけである。MIT・GPL-2.0・GPL-3.0・Artistic-2.0・Apache-2.0・EUPL-1.2 の行を byte のまま写した。

## Why

against-2 #342 は、Chestek 氏が別の提出（Linkumori・Apache-2.0 を元にした本文）で「holder が何かを知らない。非独占の被許諾者は holder か」と尋ねたことを、ACD の *holds* の不利な事実として記録する。承認済みの本文がこの名詞をどう使い、定めるかを、数を便だけに置かずに確かめられる形で残す（`review-readings-11.md` §1.572）。

## How

12-06 の系列と同じ commit（cc4fe1ac）の 56 本を、2026-12-22 に `gh api` で取り直し（10:10:07〜10:10:28 UTC）、スクリプトを当てた（モデルを通さない）。

## Constraints

数えは語の在否で、条の効果の読みではない。非独占の被許諾者がどの本文の下でどう読まれるかは、この数えでは分からない（Chestek 氏の問いに、スレッドの誰も答えていない）。ACD は *holds* を許諾の届く範囲に使うので、免責の主体を名指す用法より重い。56 本は承認済みの全部ではない。

## Change impact

against-2 #342 と objection-map O84 の逆側を書くときは、この file と `rounds/2026-06-license-discuss-linkumori-fontana-holder-widely-used-synonym-observed.txt` を当てる。

## Audience-specific notes

- **監査人**: Apache-2.0 も *copyright owner* を定めていない。定めの無い名詞は、承認済みの本文では holder でも owner でも普通である。
