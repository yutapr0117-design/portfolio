---
file: .github/scripts/count_b_topics.py
audience: ai, human (新卒), 監査人, 採用担当, 学術研究者, 第三者全般
last-updated: 2026-12-01
canonical-ref: LICENSES/ACD-OSI-BOTTLENECKS.md / LICENSES/REFLECTION-BACKFILL.md / .github/scripts/census_decision_statements.py (DECIDERS)
---

# .github/scripts/count_b_topics.py

## What

読んだ節（LICENSES/*.md の `## 1.N`）が B1〜B15 のどれに当たったかを、会話の年代ごとに数える。節の表の最後の列
（ACD への当たり方）・末尾の反映の欄・REFLECTION-BACKFILL の行の B# を節ごとに集め、表の「誰が」の列が決める側
（census の DECIDERS）の行の B# を別に数える。この列の単位も節であり、同じ B# に当たる行が一つ以上あれば 1 節として数える。`--by-year`・`--sections B10`。`--destinations` は反映の行き先（条文 = 1c・THIRD・1.4 の文書 / register = against・errata・B / 入口 = SUBMISSION-MATERIALS・REVIEWERS など / なし）× B の節の数で、2f の合成の 3 つの表を道具から作り直すための口（2026-11-16）。行き先は語で分けるので近似である（反映のセルに B# が在れば register に数える）。
（census の DECIDERS）の行の B# を別に数える。`--by-year`・`--sections B10`。`--destinations` は反映の行き先（条文 = 1c・THIRD・各版の ACD-N.M- 文書 / register = against・errata・B / 入口 = SUBMISSION-MATERIALS・REVIEWERS など / なし）× B の節の数で、2f の合成の 3 つの表を道具から作り直すための口（2026-11-16）。行き先は語で分けるので近似である（反映のセルに B# が在れば register に数える）。
（census の DECIDERS）の行の B# を別に数える。この列の単位も節であり、同じ B# に当たる行が一つ以上あれば 1 節として数える。`--by-year`・`--sections B10`。`--destinations` は反映の行き先（条文 = 1c・THIRD・各版の ACD-N.M- 文書 / register = against・errata・B / 入口 = SUBMISSION-MATERIALS・REVIEWERS など / なし）× B の節の数で、2f の合成の 3 つの表を道具から作り直すための口（2026-11-16）。行き先は語で分けるので近似である（反映のセルに B# が在れば register に数える）。

## Why

未読 0・全節反映（提出のゲート 6c）を満たした 2026-11-16、5 人で「審査で最初に問われる順」を数で決め、入口の答えの順に
使う（30 の依頼・1c の段取り案）。手で数えると数え方が人ごとに割れるので、1 つの道具に置く。

## How

対象の節は Check 501b と同じ集合（comparison・REVISION-PROTOCOL・CHANGELIST・REFLECTION-BACKFILL を除く）。
本文は次の同階層の見出しで切り、別の節の B#・発言者・日付を前の節へ混ぜない。同じ節で同じ B# は 1 回だけ数える。
表の引用中の `\|` で列をずらさず、決める側の判定は元の「誰が」の列に当てる。

年代は、見出しから記録日だけの注・編集/取得注・材料や議題の末尾の日付を除いた最初の年。
無ければ表の「誰が」「発言者」「日付」「Source」等の出所の列、次いで `rounds/YYYY-MM-license-review/discuss…` の参照を読む。
日まで含む `rounds/YYYY-MM-DD-…` の保存名は取得日にも使われるため、年の根拠にしない。
2026 年以降も同じ扱いで、2025 年を上限にしない。日付だけの注は記録日と発言日を区別できないため、出所の欄へ戻る。
どこにも帰属できなければ「不明」とし、本文にたまたま出た過去の年は会話の年に使わない。

## Constraints

- **我々の記録の中での頻度であって、審査の問いの頻度ではない。** 節は我々が選んで読んだ会話の記録で、census の候補の選び方と
  読む順の偏りがそのまま入る。入口の順に使うときは、その限定を同じ場所に書く。
- 年代は節単位の近似。複数年の会話を扱う節では上の順で最初の年を使い、発言単位の頻度とはしない。
  年代を分類できなくても、その節の B# は「不明」の列に残す。

## Change impact

- 節の表の列の並び（最後の列が ACD への当たり方）を変えると、数える列がずれる。
- `python3 -m doctest .github/scripts/count_b_topics.py` と、記録日/発言日・次の節・表内のエスケープ縦棒の対照を確認する。
  2026-11-30 の修正で、保存済み review-readings-8 の §1.511/§1.512/§1.513 はそれぞれ 2004/2020/2010 の誤分類から 2026 へ戻る。
  過去に掲載した集計表を現在の再測定結果へ書き換える変更ではない。

## Audience-specific notes

- **AI / 後任**: B の数の増減を「審査がそれを重く見る」と読まない。決める側と分類された行がある節の数も、発言の総数、発言者数、発言時の役職または審査機関の判断を直接示さない。
