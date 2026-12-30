---
file: LICENSES/APPROVED-LICENCES-DISCLAIMER-PARTIES.md
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-31
canonical-ref: LICENSES/ACD-1.6-LEGAL-HOLES-REMAINING.md (LH-137)
---

# LICENSES/APPROVED-LICENCES-DISCLAIMER-PARTIES.md

## What

OSI 承認済みの 141 本（SPDX の一覧・2026-11-25 版）について、否認と責任の限りの文が誰を守るかを分けた表。分けは 4 つで、(1) 配る者などを名指す、(2a) 権利者だけ、(2b) Contributor 型、(3) 否認なし。別の列 (A) は、配る者が自分の名で保証などを足せる明示。長い側（1,500 語以上・62 本）では (1) 39（厳しく 31・広く 41）、(2a) 11、(2b) 12、(A) 49。

末の節（2026-12-31）は、ライセンスの文を出した人（steward）が守られるか・責任を負うかに英語で答える。比べたのは 5 本と CC0-1.0 だけで、141 本の数えとは別。

## Why

議題 128 の条件 (c)。LH-137（8.1・8.2 は献呈者だけを守る）を「政策で残す」とした決定の逆側を、件数で言うため。「MIT と同じ形」は 1 本との比べで、多数派の主張ではなかった。

## How

SPDX の本文を gh api で取り、関係する文を正規表現で抜き、モデルの読み手 4 体が 1 本ずつ読んで分けた。スクリプトの数えではない。ドシエが 3 本を自分で読んで照らした。

## Constraints

- 分けはモデルの読みで、行ごとに誤りうる。直すときは、その行の本文（SPDX の text/<id>.txt）に当て、件数の行も同じ commit で直す。
- 承認の要件を述べる表ではない。否認が法域で効くかは測っていない。

## Change impact

LH-137 の行・known-limits §2 の項・against の行が、この表を引く。件数を変えたら、その 3 か所の数も直す。

## Audience-specific notes

- **監査人**: (1) の幅（31〜41）は、RECIPIENT を守る相手に挙げる 6 本と、定義で配る者を含む 4 本の扱いで決まる。表の注の列で行ごとに見える。
