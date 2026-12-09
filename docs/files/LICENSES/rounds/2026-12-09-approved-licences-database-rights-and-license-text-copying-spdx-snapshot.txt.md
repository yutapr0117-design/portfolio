---
file: LICENSES/rounds/2026-12-09-approved-licences-database-rights-and-license-text-copying-spdx-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-09
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-09-approved-licences-database-rights-and-license-text-copying-spdx-snapshot.txt

## What

SPDX が保持する OSI 承認済み 56 本で、データベースの sui generis の権（0 本・96/9 も 0・database の語は PostgreSQL の製品名 1）と、ライセンスの本文そのものの逐語の写しを許す文（8 本・7 本は冒頭・OLDAP-2.8 は末尾・条項の中は 0）を数えた。承認済みでない CC0-1.0 の 1(vi) と CC BY 4.0 の §4、GPL-3.0・LPPL-1.3c・OLDAP-2.8 の許しの行を byte のまま写した。

## Why

1.6 草案の議題 108 は LH-46（更新を続けるデータベースの作り手が、中身が Work でも抽出を訴えうる・5.6）と LH-39（本文の文の上の許し・10.3・10.5 と 6.1）を扱う。承認済みの文と、承認済みでない起草の前例を、数を便だけに置かずに確かめられる形で残す。

## How

承認済み 56 本は 12-06 に、CC0-1.0 と CC BY 4.0 は 12-09 に `gh api` で取った byte に、スクリプトを当てた（モデルを通さない）。

## Constraints

CC0-1.0 と CC BY 4.0 は OSI の承認済みではない（起草の前例で、承認の前例ではない）。56 本は承認済みの全部ではない。

## Change impact

議題 108 の LH-46・LH-39 の前例の欄は、この file で確かめる。

## Audience-specific notes

- **監査人**: CC BY 4.0 §4(b) は、受け手が自分の sui generis の権を持つデータベースを改作物とし、個々の中身は除く。LH-46 の向き（作り手が中身の抽出を訴えうる）に、語でじかに当たる型。
