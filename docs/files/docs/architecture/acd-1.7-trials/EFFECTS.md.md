---
file: docs/architecture/acd-1.7-trials/EFFECTS.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-23
canonical-ref: docs/architecture/acd-1.7-trials/check_boundaries.py / docs/architecture/acd-1.7-trials/effects/ / LICENSES/ACD-1.6-CHANGELIST-4.md (議題 137)
---

# docs/architecture/acd-1.7-trials/EFFECTS.md

## What

OpenAI Codex の反例検査（`effects/E*.json` と `check_boundaries.py --effects`）の説明。file の欄と道具の判定の読み方、限り、誰が何を照らしたか、本文の 1.7 の予行で `retain` が 1 回でなくなる 36 本の番号を持つ。

## Why

2026-12-22 の束（E 84 本）で反例検査を形を変えずに受けた。dir の README は上の段の `.md` だけを一覧に出すので、`effects/` の読み方を、番号の無い上の段の file 1 本に置いた（`BOUNDARIES.md` と同じ形・束の道具 `bundle_trial_prs.py` は番号の無い file の README の行を次の束でも保つ）。

## How

統合が書いた（機械層の設計どおり —— 機械層が便を返さなかったため統合が束ねた）。1.6 草案への結果は `python3 -I docs/architecture/acd-1.7-trials/check_boundaries.py --effects --replay --expect 88 LICENSES/ACD-1.6-DRAFT.txt` の出力（88 本とも MATCH・rc=0）。本文の照らしと 1.7 の予行の数は本文（27cebe）の便から写した。

## Constraints

採否は決めていない。提出する本文の一部ではない。結果は語の在否の一致で、法的に同じ効果であることの主張ではない。1.7 の予行の数はローカルの予行の値で、1.7 を開く日に測り直す。

## Change impact

この file を変えても本文も CI の判定も動かない（道具は "No effect on CI"）。1.7 を開く日に、全 file を 1.7 草案に当て直して数を替える。

## Audience-specific notes

- 審査者: 反例検査は比較の補助で、ACD の条文の一部ではない。`fault` と `expect` は Codex の読みである。
- 実装者: 1.7 で `retain` が切れた file を直すのは、1.7 の語へ `retain` を書き直すこと。道具の判定を緩めない。
