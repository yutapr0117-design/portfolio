---
file: docs/architecture/acd-1.8-trials/RECONCILE-YQ7-28-EVALUATION-BANDWIDTH.md
audience: ACD 本文・検証・開示担当
last-updated: 2027-01-01
canonical-ref: docs/architecture/acd-1.8-trials/RECONCILE-YQ7-28-EVALUATION-BANDWIDTH.md
---

# 評価用途にだけ転送速度をゼロとする設定を普通の帯域制限と区別する

## What

ACD 1.8 §1.10 の比較と代替案（OSD 6）。OpenAI Codex (ChatGPT) · AI-generated。

## Why

評価も留保に加え、速度だけの制限を除くと、評価だけを禁じる意思表示を「評価用は0件毎秒」と表した場合の優先関係が残る。

## How

障害時に全用途で0件になった場合と、同じ数値に「評価への利用は許諾しない」と明記した設定とを比べる。後者の表示内容を独立に検討する。 正本末尾の再検査を使い、試験対象と採用案を混同しない。

## Constraints

数値だけで許諾拒否を推定しないため、目的を巧妙に隠した制限には判定が残る。取得サービスの提供義務も生じさせない。

## Change impact

比較元に対する差は +28 語。条番号と順序を保ち、§1.10 だけが変わる。効果の目印の新規欠落 0 件、and / or 混在の新規候補 0 件。

## Audience-specific notes

同じ転送速度でも権利留保の表明を独立に読めること。単なる運用停止から許諾撤回を推定しないこと。 判断が済むまで審査版の説明には反映しない。
