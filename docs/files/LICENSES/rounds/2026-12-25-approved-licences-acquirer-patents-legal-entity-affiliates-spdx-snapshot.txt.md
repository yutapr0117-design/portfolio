---
file: LICENSES/rounds/2026-12-25-approved-licences-acquirer-patents-legal-entity-affiliates-spdx-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-25
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-25-approved-licences-acquirer-patents-legal-entity-affiliates-spdx-snapshot.txt

## What

SPDX が保持する OSI 承認済みの本文 141 本のうち、特許の語が在る 82 本を、「許諾者を取り込んだ会社の自分の特許」で数えた。その場合を名指して外す物は 0、寄与の時の特許に限って結果として外す物は 1（OLFL-1.3）、許諾する者を同じ支配の下の会社の全部と定める物は 4（Apache-2.0・ECL-2.0・MulanPSL-2.0・Nokia）、後から得る特許に語で届く物は 33。根拠の 15 か所を byte のまま写した。

## Why

1.5・1.6・1.7 草案は、承継した会社の自分の特許を語で外す（1.3・7.2(a)）。承認済みの本文に同じ外し方の前例が在るかを、全数で言うため（`review-readings-14.md` §1.612・against-2 #362・errata E112）。

## How

commit cc4fe1ac の `text/<id>.txt` を `gh api` で取り、スクリプトを当てた（モデルを通さない）。古い名の 13 id は本文が無い（いまの名の側で数えた）。

## Constraints

数えは語の在否で、条の効果の読みではない。型の外の言い方は拾わない。Apache-2.0 の *Legal Entity* は「いつの時点の支配か」を書いていない。GPL・LGPL・AGPL は版ごとに複数の id が在るので、本数は独立した文書の数ではない。

## Change impact

#362・E112・1.8 の材料に、この型と数を書くときは、この file を当てる。

## Audience-specific notes

- **監査人**: ECL-2.0 は、定義は広いが、第 3 条が雇われた個人の寄与の特許を絞る（同じ file の行）。
