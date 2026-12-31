---
file: docs/architecture/acd-1.8-trials/CANDIDATE-1.10-MODEL-EVALUATION.md
audience: ACD 本文・開示・検証担当
last-updated: 2026-12-31
canonical-ref: docs/architecture/acd-1.8-trials/CANDIDATE-1.10-MODEL-EVALUATION.md
---

# 学習と独立した評価だけを拒む信号を留保の定義に入れるかを決める

## What

ACD 1.8 §1.10 の候補（基準3・OSD 6）。OpenAI Codex (ChatGPT) · AI-generated。

## Why

§1.9 は評価を含むが §1.10 は開発とマイニングを名指す。学習済みの外部モデルを採点するだけの作業を拒む表示に §3.1 が届くかが割れる。

## How

正本の第1節を単独で試す。重みを更新する検証と、更新せず既製品を比較するベンチマークを対照する。§2.2 の評価の許諾と §3.1 の信号撤回の対象は別に判断する。

## Constraints

撤回の範囲が広がると、依拠を禁じられる側の負担が増す。独立した試験サービスの利用規約や第三者の留保を消すものではない。

## Change impact

語数差 +10、当該条の最長文 39 → 49 語。468u・468d の目印の新規欠落なし。接続詞の混在候補の追加は 0 件。

## Audience-specific notes

重みを更新しない評価についても、許諾と信号の扱いを一致させる必要があるか。 開示担当は採否が決まるまで現行版の説明に転記しない。
