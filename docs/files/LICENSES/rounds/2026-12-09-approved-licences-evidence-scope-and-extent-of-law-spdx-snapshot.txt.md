---
file: LICENSES/rounds/2026-12-09-approved-licences-evidence-scope-and-extent-of-law-spdx-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-09
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-09-approved-licences-evidence-scope-and-extent-of-law-spdx-snapshot.txt

## What

SPDX が保持する OSI 承認済み 56 本で 2 つを数えた。(A) 「ある事実は〜を示さない・証明しない」という証拠の評価の文（0 本）と、「ある事実だけでは許諾の範囲に入らない」という範囲の文（8 本）。(B) 法の許す限りの句（22 本・33 か所・1 本につき多くて 3 か所・2 形）。代表の行を byte のまま写した。

## Why

1.6 草案の議題 108 は T193（2.3(b) の後の *does not by itself show* を範囲の文へ書き直すか）と T170（法の許す限りの句を 2.7 に寄せるか）を扱う。承認済みの文がどちらをどう書くかを、数を便だけに置かずに確かめられる形で残す。

## How

12-06 に `gh api` で取った 56 本の byte（`2026-12-06-approved-licences-burden-made-available-registration-spdx-snapshot.txt` と同じ）に、スクリプトを当てた（モデルを通さない）。MPL-2.0 の否認の枠の「*」は語を割るので外して数えた。

## Constraints

56 本は承認済みの全部ではない。数えは語と文の型の在否で、条の効果の読みではない。証拠の形を退ける批判が範囲の形を受け入れるかは、この数えでは決まらない。

## Change impact

議題 108 の T193・T170 の前例の欄は、この file で確かめる。

## Audience-specific notes

- **監査人**: (B) の 2 形を使う本（GPL・LGPL・AGPL・EUPL）は、保証の否認と責任の制限のように場所で形を分ける。1 つの総則の条に句を寄せる型は、この数えでは見ていない。
