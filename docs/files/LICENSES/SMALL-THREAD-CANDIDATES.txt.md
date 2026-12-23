---
file: LICENSES/SMALL-THREAD-CANDIDATES.txt
audience: ai, 監査人
last-updated: 2026-12-23
canonical-ref: LICENSES/AS-OF.md（「未読スレッドの残り（2 通以下の会話）」の行）/ LICENSES/READ-THREADS.txt / .github/scripts/_lib_census_small.py / .github/scripts/census_decision_statements.py
---

# LICENSES/SMALL-THREAD-CANDIDATES.txt

## What

2 通以下の会話のうち、決める側が 120 語以上書いたものの一覧（1 行 1 会話・会話の始まりの日付・決定の形の印 `D` か `-`・件名）。AS-OF の「未読スレッドの残り（2 通以下の会話）」の母数になる。2026-12-23 の最初の一覧は 179 行（うち `D` が 45）。

## Why

`THREAD-CANDIDATES.txt` の候補は 3 通以上の会話だけで、2 通以下の会話の決める側の通（委員会の報告・憲章・作業部会の創設ほか）は、どの一覧にも出なかった（採掘の測り・2026-12-23）。議題 152（5 / 0 / 0）は、提出のゲート 6c の母数を、決める側の通を含む会話の全部へ広げると決めた。門で止めるのは決定の形の会話まで、残りは読み切るまで ADVISORY で鳴らす。

## How

`census_decision_statements.py threads <out.json> --pin` が、いまの出力（`<out>.small-decider.json`）の会話を足して書く（`_lib_census_small.write_small`）。頭の `# small-definition:` の行は、census の候補の定義の指紋と 2 通以下の閾値から作った指紋である。読了は `READ-THREADS*.txt` に同じ日付と件名で書く（`record_read.py`）。数えは一覧と読了の積で、アーカイブの写しが無くても出せる（`_lib_census_small.py --counts`）。

## Constraints

一度入った行は外さず、一度付いた `D` も外さない（冊が増えて語の一致が動いても、型を変えて数え直しても、母数は縮まない）。定義を変えたら `--pin` で回し直す（指紋が合わなければ Check 498 (h2) が止める）。「2 通以下」は件名で分けた会話の数なので、件名を変えて続いた会話の頭と、同じ件名の前の会話の遅い尾も入る（出力の `continued_as` と `tail_of` が印を付ける・外さない）。

## Change impact

`AS-OF.md` の「2 通以下の会話」の行の数（Check 498 (h) が一覧と読了から導いて照らす）と、Check 498 (h) の ADVISORY（未読の数）がこの file を数える。提出のゲート 6c（決定の形の未読）もここを読む。

## Audience-specific notes

- **監査人**: 各行の件名は公開アーカイブの月で引ける。`D` の定義は、最初の通が決める側で決定の段落を持つ会話（3 通以上の会話の `decision_form` と同じ）。
- **AI**: 行を手で足したり消したりしない。足すのは道具の `--pin`、読了は `record_read.py`。
