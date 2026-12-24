---
file: LICENSES/rounds/2026-12-24-approved-licences-upl-blueoak-bsd-2-clause-patent-full-text-spdx-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-24
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-24-approved-licences-upl-blueoak-bsd-2-clause-patent-full-text-spdx-snapshot.txt

## What

SPDX が保持する OSI 承認済みの 3 本（UPL-1.0・BlueOak-1.0.0・BSD-2-Clause-Patent）の本文の全体を、byte のまま写した。どれも許容型で、特許を明示して許諾する。

## Why

ドシエは、特許の側で ACD に最も近い承認済みのライセンスとしてこの 3 本を引く（`ACD-1.0.submission-reference.md` の 2 節・`ACD-1.0.comparison.md` の 1 節・`ACD-1.0.gap-measurements.md` の 1.135）。これまで `rounds/` には UPL-1.0 の 1 行しか無く、ほかの 2 本の引用を、このリポジトリの中の写しに当てられなかった。

## How

2026-12-24 に `gh api`（raw）で `spdx/license-list-data` の main から取った（モデルを通さない）。各 file の byte 数・sha256・最後に触った commit を、写しの区切りの行に書いた。

## Constraints

- 無改変保存の場所なので本文を直さない（`rounds/README.md`）。
- SPDX の本文は写しで、ライセンスの steward 自身の file ではない。OSI の頁の字とは照らしていない。
- 3 本の読みではない。ACD との優劣も述べない。

## Change impact

3 本の引用を足すか直すときは、この file の字に当てる。SPDX が本文を直したら、新しい日付の写しを足す（この file は書き換えない）。

## Audience-specific notes

- **監査人**: 区切りの行の sha256 を、SPDX の同じ commit の file と照らせる。BlueOak-1.0.0 の *Acceptance*・*Notices*・*Patent* の節、BSD-2-Clause-Patent の特許の段の (a)(b)、UPL-1.0 の Larger Works の行が、ドシエが引く所である。
