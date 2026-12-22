---
file: docs/architecture/acd-1.7-trials/BOUNDARIES.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-22
canonical-ref: docs/architecture/acd-1.7-trials/check_boundaries.py / docs/architecture/acd-1.7-trials/boundaries/ / LICENSES/ACD-1.6-CHANGELIST-4.md (議題 137)
---

# docs/architecture/acd-1.7-trials/BOUNDARIES.md

## What

OpenAI Codex の境界テスト（`boundaries/B*.md` の fixture と `check_boundaries.py`）の説明。fixture の形と道具の判定の読み方、限り (a)〜(c) と B020 の注、誰が何を照らしたか、本文が 1.7 の予行で当て直して崩れた keep の 11 本の表を持つ。

## Why

束 6d（議題 137 の受け方・2026-12-22）で境界テストを形を変えずに受けた。dir の README は上の段の `.md` だけを一覧に出すので、`boundaries/` の 88 本と道具の読み方を、番号の無い上の段の file 1 本に置いた（束の道具 `bundle_trial_prs.py` は番号の無い file の README の行を次の束でも保つ）。

## How

機械層が書いた。1.6 草案への結果は `python3 docs/architecture/acd-1.7-trials/check_boundaries.py LICENSES/ACD-1.6-DRAFT.txt docs/architecture/acd-1.7-trials/boundaries/*.md` の出力（88 本とも MATCH・`--replay` rc=0）。1.7 の予行の表は本文（27cebe）の当て直しの記録から写した。

## Constraints

採否は決めていない。提出する本文の一部ではない。結果は語の在否の一致で、法的に同じ効果であることの主張ではない。B034 以降は 1.7 にまだ当てていない。

## Change impact

この file を変えても本文も CI の判定も動かない（道具は "No effect on CI"）。1.7 を開く日に、全 fixture を 1.7 草案に当て直してこの表を替える。

## Audience-specific notes

- 審査者: 境界テストは比較の補助で、ACD の条文の一部ではない。
- 実装者: 崩れた keep を直すのは、1.7 の語へ keep・context（語順が変わる B005・B016 は adverse も）を書き直すこと。道具の判定を緩めない。

- 写しの言い換え（束の日）: B027 の写しの What の題は、Check 436 の語の一覧（規範層に残してはならない defer 理由の語）の 1 語を持っていた。ライセンスの中身（相互運用の調査に許しを要しない）を言う文で defer 理由ではないので、写しだけを「事前の書面による許し」と言い換えた。fixture の本体は Codex の字のまま。
