---
file: docs/architecture/acd-1.7-trials/COMPARISON.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-21
canonical-ref: docs/architecture/acd-1.7-trials/README.md / LICENSES/ACD-1.6-CHANGELIST-4.md (議題 137)
---

# docs/architecture/acd-1.7-trials/COMPARISON.md

## What

Codex の比較表 (元の名は docs/architecture/acd-1.7-trials/README.md・PR 9538)。各案の file と同じ節の形 (「## N.」) を byte のまま持つ。

## Why

OpenAI Codex が生成した未採用の比較案で、人も法律家も起草していない。提出する本文 (どの版の ACD) の一部ではなく、1.7 は確定していない。議題 137 で形を変えずに材料として受けた。採否は 1.7 の作業場が議題 136 の物差しで決める。

## How

本体は Codex の PR の file を byte のまま取り込んだもの。自己申告の数 (語数・45 語超の文・504・(u)・362) は、1.7 の全数の表を作る時に機械層が `measure_trial_book.py` で 1.7 の草案に当てて測り直す (議題 137)。

## Constraints

提出する本文の一部ではない。凍結した版・1.6 草案・GATE-PIN の対象には触れない。提出の材料 (SUBMISSION-MATERIALS・REVIEWERS) からこの dir へ link しない。

## Change impact

この file を変えても本文は動かない。1.7 の全数の表の行が file 名を引くので、名を変えるときは表も直す。

## Audience-specific notes

- 審査者: 名の 1.7 は作業場の名ではない。未採用の比較案である。
- 実装者: 採るときは LICENSES の試作の冊の手順 (Before / After・反例・測り・合議) を通す。
