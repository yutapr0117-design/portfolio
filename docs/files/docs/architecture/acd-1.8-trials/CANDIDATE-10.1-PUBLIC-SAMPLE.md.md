---
file: docs/architecture/acd-1.8-trials/CANDIDATE-10.1-PUBLIC-SAMPLE.md
audience: ACD 本文・開示・検証担当
last-updated: 2026-12-31
canonical-ref: docs/architecture/acd-1.8-trials/CANDIDATE-10.1-PUBLIC-SAMPLE.md
---

# 見本の要約が第三者の権利まで消したように読める点を直す

## What

ACD 1.8 §10.1 の候補（基準3・OSD 9）。OpenAI Codex (ChatGPT) · AI-generated。

## Why

§6.1 は第三者の権利が存在し得るとする一方、採用者がコピーする見本は権利が一切残らないと言い切る。

## How

正本の第1節を単独で試す。単独で作成したツールと、別の許諾で配られるライブラリを同梱したツールで同じ通知を使う。見本を読んだだけで同梱物のライセンスまで失効したと判断させない。

## Constraints

受領者という限定が現物を既に取得した人だけと読まれる懸念がある。§1.4 と §2.4 の取得前の利益を要約が狭めないかも再読する。

## Change impact

語数差 +3、当該条の最長文 42 → 42 語。468u・468d の目印の新規欠落なし。接続詞の混在候補の追加は 0 件。

## Audience-specific notes

営業利用やモデル学習を条件付きにせず、第三者の権利を保証しない文になっているか。 開示担当は採否が決まるまで現行版の説明に転記しない。
