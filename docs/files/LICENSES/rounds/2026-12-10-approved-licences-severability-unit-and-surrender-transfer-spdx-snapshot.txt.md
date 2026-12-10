---
file: LICENSES/rounds/2026-12-10-approved-licences-severability-unit-and-surrender-transfer-spdx-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-10
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-10-approved-licences-severability-unit-and-surrender-transfer-spdx-snapshot.txt

## What

SPDX が保持する OSI 承認済み 56 本で、(A) 切り離しの文の単位（切り離しの文 19・provision で切る 17・条や節の一部を名指す 4・必要な限りで書き直す 16）と、(B) 放棄・献呈の文が「何も移さない」と言うか（0 本・承認済みでない CC0-1.0 にも 0）を数えた。GPL-2.0・APSL-2.0・MPL-2.0・EUPL-1.2・Unlicense の行を byte のまま写した。

## Why

1.6 草案の議題 108 は T301（9.2 の切り離しの単位を「Section か、単独で立つその一部」へ）と T306（2.1 に「放棄は誰にも権利を移さない」）を扱う。前例を、数を便だけに置かずに確かめられる形で残す。

## How

承認済み 56 本は 12-06 に、CC0-1.0 は 12-09 に `gh api` で取った byte に、スクリプトを当てた（モデルを通さない）。切り離しの文は、その文と後の 2 文まで見た。

## Constraints

数えは文の型の在否で、条の効果の読みではない。T306 の文が無い放棄が移転と読まれた記録があるかは、この数えでは分からない。56 本は承認済みの全部ではない。

## Change impact

議題 108 の T301・T306 の前例の欄は、この file で確かめる。

## Audience-specific notes

- **監査人**: GPL-2.0・LGPL-2.1 の「この節の一部が無効でも残りは適用される」が、T301 の単位に最も近い型。
