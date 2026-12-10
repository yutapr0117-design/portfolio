---
file: LICENSES/rounds/2026-12-10-approved-licences-licensor-non-assertion-recount-spdx-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-10
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-10-approved-licences-licensor-non-assertion-recount-spdx-snapshot.txt

## What

SPDX が保持する OSI 承認済み 56 本で、ライセンサー自身の不行使・行使の放棄（2 本: CECILL-2.1 の特許・EUPL-1.2 の人格権）と、頒布する者が技術的手段の回避を禁じる法的な力を放棄する型（4 本: GPL-3.0・LGPL-3.0・AGPL-3.0・CAL-1.0）を数え直した。陪審の放棄（3 本）は手続きで、外した。代表の行と CECILL-2.1 8.2 の責任の制限の行を byte のまま写した。あわせて、譲受人に義務を負わせる約束を数えた（CECILL-2.1 の特許の 1 本だけ —— 12-05 の transfer-covenant-beneficiary の写しは 7 本だけを見ていて、CECILL-2.1 を含まない。1.6 草案 7.5 の型の祖先で、特許に限る）。

## Why

採掘は 2026-12-10 に「ライセンサー自身の不主張の約束は承認済み 56 本に 0」と書き、議題 108 の決定の行・§138・UNIQUE-READING・逐条がそれを写した。語の型を 3 つ（will not assert・agrees not to assert・covenant not to sue）に絞っていた。統合が言い換えて当てると在った。この file はその「0」を訂正する。

## How

12-06 に `gh api` で取った 56 本の byte（`2026-12-06-approved-licences-burden-made-available-registration-spdx-snapshot.txt` と同じ）に、型を広げたスクリプトを当てた（モデルを通さない）。

## Constraints

不主張の型は承認済みに在るが、それを責任の制限の外に名指す型（T308 の形）は 0 のまま。CECILL-2.1 8.2 の「この契約の下の約束に限る」は 2 通りに読める —— (i) 約束（特許の不行使など）の違反の責任は残る、(ii) 責任の範囲を約束に限るだけで、約束の違反については何も言わない。本文はどちらとも決めない。56 本は承認済みの全部ではない。

## Change impact

議題 108 の決定の行・試作の §138・UNIQUE-READING・逐条の「不主張の約束は 0」は、この file で直す（統合が 1 本で）。

## Audience-specific notes

- **監査人**: 最初の数えの 3 つの語は、GPL-3.0 族では「patent license」の定義の中にだけ出る（N の列）。ライセンサーの約束ではない。
