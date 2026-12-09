---
file: LICENSES/rounds/2026-12-09-approved-licences-contributor-origin-on-behalf-spdx-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-09
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-09-approved-licences-contributor-origin-on-behalf-spdx-snapshot.txt

## What

SPDX が保持する OSI 承認済み 56 本で、寄与と寄与者の定義を数えた。代わりに出された者を許諾者とする Apache 型 2 本、寄与者自身か代わりの者が加えた物だけを寄与とする EPL・CPL 型 3 本、寄与から定めた種類を外す文 3 本、作る・持つで寄与者を定める型 8 本、頒布で定める型 3 本、「寄与した者」で定める型 1 本。Apache-2.0・EPL-1.0・EPL-2.0・MPL-2.0 の定義の行を byte のまま写した。

## Why

1.6 草案の議題 108 は T192（10.4 は提出者を献呈者にするが、10.2 は他人の通知を物と一緒に渡すだけでは適用しないとする —— 他人の ACD の library を pull request で入れた人に逆の答え）を扱う。試作の前例の列は Apache の 1 本だけだったので、56 本の全部で数えた。

## How

12-06 に `gh api` で取った 56 本の byte（`2026-12-06-approved-licences-burden-made-available-registration-spdx-snapshot.txt` と同じ）に、スクリプトを当てた（モデルを通さない）。EPL-2.0 の曲がった引用符はまっすぐにしてから当てた。

## Constraints

EPL-1.0・CPL-1.0 の除外は「別の module で、派生物でない」の 2 条件。手を入れた部分の扱いを書く文は、どの本にも無い。56 本は承認済みの全部ではない。

## Change impact

議題 108 の T192 の前例の欄は、この file で確かめる。

## Audience-specific notes

- **監査人**: EPL-1.0・CPL-1.0 は寄与者を「頒布する者」と広く定めるが、寄与の定義の origin の句で、その人の寄与に数える物を絞る。定義の片方だけを見ると逆に読める。
