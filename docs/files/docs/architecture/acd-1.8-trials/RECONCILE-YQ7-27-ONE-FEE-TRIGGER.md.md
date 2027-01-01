---
file: docs/architecture/acd-1.8-trials/RECONCILE-YQ7-27-ONE-FEE-TRIGGER.md
audience: ACD 本文・検証・開示担当
last-updated: 2027-01-01
canonical-ref: docs/architecture/acd-1.8-trials/RECONCILE-YQ7-27-ONE-FEE-TRIGGER.md
---

# 特許許諾と不行使の約束を一括するとだけ追加費用が発生する場合を切り分ける

## What

ACD 1.8 §1.7 の比較と代替案（支配の判定）。OpenAI Codex (ChatGPT) · AI-generated。

## Why

行為の種類と追加支払の有無を分けても、束ねたときだけ課金される二つの行為を別々に無料と判定すると、同時には行えない許諾が両方成立するように見える。

## How

単独なら無料のAとB。先にAを許諾済みなら、Bの時点で追加の支払が発生するかを改めて問う。順序を逆にした例も確認する。 正本末尾の再検査を使い、試験対象と採用案を混同しない。

## Constraints

同時で優先関係がないときに恣意的に順番を選ぶ根拠にはできない。不可分の負担を無視する読みなら採らない。

## Change impact

比較元に対する差は -5 語。条番号と順序を保ち、§1.7 だけが変わる。効果の目印の新規欠落 0 件、and / or 混在の新規候補 0 件。

## Audience-specific notes

既発生の定額費と後発の組合せ課金を区別し、同時履行できない権限を二重計上しない読みに限定すること。 判断が済むまで審査版の説明には反映しない。
