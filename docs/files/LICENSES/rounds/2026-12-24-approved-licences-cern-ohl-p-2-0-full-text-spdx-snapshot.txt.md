---
file: LICENSES/rounds/2026-12-24-approved-licences-cern-ohl-p-2-0-full-text-spdx-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-24
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-24-approved-licences-cern-ohl-p-2-0-full-text-spdx-snapshot.txt

## What

SPDX が保持する OSI 承認済みの CERN-OHL-P-2.0（許容型のハードウェアのライセンス）の本文の全体を、byte のまま写した。

## Why

ドシエは、特許の許諾がモデルに最も近く届きうる承認済みのライセンスとして CERN-OHL-P-2.0 を引き、1.4（Product の定義）・3.1（通知）・4（Product の譲渡）・6.1（特許の許諾）・6.2（特許訴訟による終了）を名指す。これまで `rounds/` に本文が無く、条番号つきの言明をこのリポジトリの中の写しに当てられなかった。

## How

2026-12-24 に `gh api`（raw・commit を名指し）で `spdx/license-list-data` から取った（モデルを通さない）。byte 数・sha256・最後に触った commit を、写しの区切りの行に書いた。

## Constraints

- 無改変保存の場所なので本文を直さない（`rounds/README.md`）。
- SPDX の本文は写しで、steward 自身の file ではない。OSI の頁の字とは照らしていない。
- ライセンスの読みではない。ACD との優劣も述べない。

## Change impact

CERN-OHL-P-2.0 の引用を足すか直すときは、この file の字に当てる。UPL-1.0・BlueOak-1.0.0・BSD-2-Clause-Patent は対の写しに在る。

## Audience-specific notes

- **監査人**: 区切りの行の sha256 を、SPDX の同じ commit の file と照らせる。
