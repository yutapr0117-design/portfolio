---
file: docs/architecture/acd-1.7-trials/REAPPLY-5251.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-25
canonical-ref: docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md / docs/architecture/acd-1.7-trials/INDEX-RECEIVED.md
---

# docs/architecture/acd-1.7-trials/REAPPLY-5251.md

## What

OpenAI Codex の 5 波（SC17・RV17・DP17・KL17・CQ17R）の記録を、議題 141 で採った字（79 組・5,251 語）へ当て直した数と、引いた句が条に無い記録の番号。当て: 採掘役（Claude Code）。

## Why

記録は 93 組か 92 組の試案に当てて書かれている。採用の字では句が無い記録が在り、束の README に番号を並べると長くなるので、1 冊に分けた。

## How

記録が条を名指して引く句を取り出し、採用の字の同じ条に在るかを見た。空白は 1 つに均した。

## Constraints

- 記録の字は直さない（議題 137）。この file は当ての結果だけを持つ。
- 条文の案でも採否でもない。提出の材料から link しない。

## Change impact

1.7 の本文が動いたら、番号を当て直すか、当てた版の断りを残す。

## Audience-specific notes

- **AI / 後任**: 「条に無い」を「論点が消えた」と読まない。1.6 の字へ戻した所が大半である。
