---
file: LICENSES/rounds/2026-12-24-osi-page-only-licences-mit-cmu-nist-software-gpl-1-0-full-text-spdx-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-24
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-24-osi-page-only-licences-mit-cmu-nist-software-gpl-1-0-full-text-spdx-snapshot.txt

## What

SPDX が保持する 3 本（MIT-CMU・NIST-Software・GPL-1.0-only）の本文の全体を、byte のまま写した。どれも、OSI の頁には在るが、SPDX が OSI 承認の印を付けた 141 本の外に在る。

## Why

ドシエは、承認済みのライセンスの数えに SPDX の印の付いた 141 本を使う（`ACD-1.0.gap-measurements.md` の 1.133）。OSI の頁には、その外に 8 本が在る（議題 162）。8 本のうち SPDX に本文が在る 3 本を置いて、条件の有無と *patent* の語についてのドシエの言明を、このリポジトリの中の写しで確かめられるようにする。

## How

2026-12-24 に `gh api`（raw・commit を名指し）で `spdx/license-list-data` から取った（モデルを通さない）。各 file の byte 数・sha256・最後に触った commit を、写しの区切りの行に書いた。

## Constraints

- 無改変保存の場所なので本文を直さない（`rounds/README.md`）。
- SPDX の本文は写しで、steward 自身の file ではない。OSI の頁の字とは byte で照らしていない。
- 残りの 5 本（eCos-2.0・wxWindows・Jabber・MITRE CVW・Los Alamos）は、この commit の SPDX に本文の file が無く、この写しにも無い。
- ライセンスの読みではない。OSI に承認されているかは OSI の頁が示す。

## Change impact

3 本の引用を足すか直すときは、この file の字に当てる。

## Audience-specific notes

- **監査人**: 3 本とも *patent* の語は本文に 0 回である（区切りの間を数えれば確かめられる）。MIT-CMU と NIST-Software は通知の保持を条件にし、GPL-1.0 は copyleft である。
