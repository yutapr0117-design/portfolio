---
file: docs/architecture/acd-1.8-trials/SUBMISSION-SWAP-1.8.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-28
canonical-ref: docs/architecture/acd-1.8-trials/SUBMISSION-SWAP-1.8.md / LICENSES/ACD-1.0.submission.md
---

# docs/architecture/acd-1.8-trials/SUBMISSION-SWAP-1.8.md

## What

出す版を ACD-1.4 から 1.8 へ替える日に、何をどの順で行い、同じ PR で何を替えるかの作業の表。提出の材料そのものではない。

## Why

議題 199（5/0/0）が「本人が出せる」状態の条件を 1 本の順序にした。替える日に見落としが出ないよう、順序と止める Check を先に書く。

## How

ドシエの役が書く。1.4 → 1.7 の準備（`docs/architecture/acd-1.7-trials/swap-to-1.7/`）の上に 1.8 の分を重ねる。数は `KNOWN-LIMITS-DELTA.md` の E が持つ。

## Constraints

`SUBMISSION-TARGET` の切り替えは確定の後に別の議題にかける。AI は送る文を書かない（B14・議題 3b）。法律家は見ていない。

## Change impact

この file を変えても、提出の材料も Check も動かない。9 の日に、2 の一覧を同じ PR で替える材料になる。

## Audience-specific notes

- 審査者: 未確定の作業場。
- 実装者: 9 の日の前に、2 の一覧を `SUBMISSION-TARGET` を替えた枝で CI に当て、RED の場所と突き合わせる。
