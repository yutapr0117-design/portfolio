---
file: LICENSES/ACD-1.5-EXAMPLES-MATERIAL.md
audience: 本文役（1.5 の試作）, ai
last-updated: 2026-12-03
canonical-ref: LICENSES/ACD-1.5-DRAFT.txt (草案) / LICENSES/ACD-1.4.txt (確定版) / LICENSES/EXAMPLES.md
---

# LICENSES/ACD-1.5-EXAMPLES-MATERIAL.md

## What

1.5 草案と ACD-1.4 を同じ架空の事実に当てて比べる**例**（英語・別の AI の PR 6760〜6779）。版の比較と定義の範囲の 2 節。本文役の作業場の材料で、外向きの文書ではない。

## Why

- 合議（2026-12-03・examples の 62 本・乙）で、1.5 草案と比べる例は外向きに置かないと決めた（議題 2′・5「外向きは 1.5 草案を宣伝しない」）。置き場は本文役の希望による。
- 1.5 は確定も適用もしていない草案。門の読み（2026-12-04 以降）の後の試作の反例と効果の比較の材料で、まだ誰も試作に当てていない。

## How

- 各例は元の PR の文のまま。草案は動くので、草案への固定 sha の link は持ち込まず「1.5 draft §x.y」の条番号だけを残した。1.4 への link は相対の `#L`。
- 採掘の照合（2026-12-03）では、20 本とも草案（`76e30c3`）の語どおりで、引く条の語は今の main でも変わっていない。草案が動いたら、例が引く条を当て直す。

## Constraints

- 入口の文書（REVIEWERS・提出の材料・FAQ・ADOPTING）から link しない。
- 1.5 を確定・適用したものとして書かない。

## Change impact

- 草案の条番号は草案が直されると動く。例が引く条（1.5 draft §x.y）は、試作に使う前に今の草案で当て直す。
- 作業記録として Check 470d の外向きの面から外した（`_lib_quotation_faces.py` の `_NOT_OUTWARD470D`・理由つき）。

## Audience-specific notes

- **本文役**: 門の読み（2026-12-04 以降）の後、例を試作の反例と効果の比較に使う。使ったら試作の記録の側に節の番号を書く。
- **統合・審査者向けの文書を書く人**: 入口の文書からこの冊へ link しない（議題 2′・5）。
