---
file: LICENSES/rounds/2026-12-28-approved-licences-construction-rule-and-warranty-scope-spdx-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-28
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-28-approved-licences-construction-rule-and-warranty-scope-spdx-snapshot.txt

## What

SPDX が保持する OSI 承認済み 56 本で、(1) 解釈の規則と (2) 免責の対象を数えた。(1) 解釈の規則を持つのは 8 本で、8 本とも「起草者に不利に読む規則を外す」型（APSL-2.0・CDDL-1.0・MPL-1.1・MPL-2.0・OSET-PL-2.1・RPL-1.5・SPL-1.0・Watcom-1.0）。「受け手に有利な読みが勝つ」型は 0。(2) "AS IS" の文に data を名指すのは Unicode-3.0 の 1 本で、data files は許諾の対象そのもの。許諾の対象の外の出力や結果まで免責を広げる本は 0。9 本の行を byte のまま写した。

## Why

OpenAI Codex の 1.8 の試作の案（PM17-0024・R27-0038 = §9.1 の範囲、PM17-0013・R27-0036 = §8.1 を Result へ広げる）を 2026-12-28 に Claude が読んだ。採るかの判断に前例の数えが要るので、数を便だけに置かずに確かめられる形で残す。

## How

`2026-12-28-approved-licences-no-narrowing-limited-to-copies-spdx-snapshot.txt` と同じ commit（cc4fe1ac）・同じ取得（2026-12-28 11:14:52 UTC に終えた 56 本）に、スクリプトを当てた（モデルを通さない）。型の正規表現は file の頭に書いた。

## Constraints

言い換えた形は拾わない（「the Program and its output」を別の語で書いた免責など）。56 本は承認済みの全部ではない。§9.1 の 1・2 文目に前例が無いことは、承認されないことを意味しない —— 受け手に 56 本に無い得を与える、とも読める（file の末尾に両方の読みを置いた）。

## Change impact

1.8 の §9.1・§8.1 の案を採るかを決めるとき、開示（9.1 は境の判断に掛からない・Result の保証は 5.5(a) の別の条件）を書くときは、この file を当てる。起草者に不利な解釈の準則を外す先例は `ACD-1.0.review-responses-boilerplate.md` の Q23 の段（2026-11-12 の全アーカイブの走査）にも在り、ここは 56 本の byte の数えで補う。

## Audience-specific notes

- **監査人**: §9.1 の「受け手に有利な読み」は 56 本に前例が無い。前例の無い規則を境の判断まで広げる案（PM17-0024）は、審査者に新しい問いを渡す向きで、締める案（R27-0038）は 1 文目の "that its words allow" が既に同じ限りを持つ —— どちらも採らずに開示で足りる、が採掘の読み。
