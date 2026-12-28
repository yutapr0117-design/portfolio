---
file: LICENSES/rounds/2026-12-28-approved-licences-no-narrowing-limited-to-copies-spdx-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-28
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-28-approved-licences-no-narrowing-limited-to-copies-spdx-snapshot.txt

## What

SPDX が保持する OSI 承認済み 56 本で、「後の版や終了があっても、既に持っている物の許しは残る」の働きをする条を数えた。15 本に在り、14 本は公表された物か受け取った物に限る（版の条 9 本 = APSL-2.0・MPL-1.1・PHP-3.01・RPL-1.5・SPL-1.0・Watcom-1.0・CPL-1.0・EPL-1.0・EPL-2.0、終了の条 5 本 = GPL・AGPL・LGPL の族）。限りの無い形は CAL-1.0 の「撤回できない」の 1 本だけで、狭めの話ではない。15 本の行を byte のまま写した。

## Why

議題 198（2026-12-28）は 1.8 の試作の §7.1 から「for any copy of the Work made available」の限りを外す。承認済みの本文が同じ働きの条をどう限っているかを、数を便だけに置かずに確かめられる形で残す（本文が 1.8 の一覧の行に、条件 (1)〜(3) として書く）。

## How

12-06 の系列と同じ commit（cc4fe1ac）の 56 本を、2026-12-28 に `gh api` で取り直し（11:14:52 UTC に終えた）、スクリプトを当てた（モデルを通さない）。

## Constraints

15 本の条はどれも、許諾者の後の言明そのものを扱う条ではない。働きが近いだけで、§7.1 と同じ条ではない。言い換えた形は拾わない。56 本は承認済みの全部ではない。

## Change impact

1.8 の一覧の §7.1 の行・開示（LH-4）・議題 198 の記録を書くときは、この file を当てる。議題 95（T245）の数えは `2026-12-06-approved-licences-burden-made-available-registration-spdx-snapshot.txt` に在り、ここでは開き直さない。

## Audience-specific notes

- **監査人**: 前例の限りは「受け取っていない物に約束しない」慎重さとも読める。§7.1 から限りを外すのは受け手に広い向きで、前例の通例から離れる —— 両方の読みを同じ所に置いた。
