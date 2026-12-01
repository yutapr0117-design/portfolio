---
file: LICENSES/ACD-1.0.review-readings-6.md
audience: ai, human (新卒), 監査人, 採用担当, 学術研究者, 第三者全般
last-updated: 2026-12-02
canonical-ref: LICENSES/ACD-1.0.review-readings.md / LICENSES/AS-OF.md
---

# LICENSES/ACD-1.0.review-readings-6.md

## What

未読の OSI スレッドのうち 2002〜2003 と 2009〜2010 に始まるものを読んだ記録（節 1.450 から）。書き手は portfolio-9b（2026-11-15 の割り振り）。

## Why

2026-11-15 にオーナーが「未読の OSI スレッドを 5 人で無くして、反映して」と依頼した。5 人が同じ文書に並行して書くと
衝突し、1 つの文書が 1,000 行（Check 365）へ伸びるので、年の帯ごとに書き場所と節番号の帯を分けた。

## How

§1.459・§1.460 は、過去の人間の起草者に対する言語の助言を ACD の AI による条文起草と区別する。人間の目標・全体方針は来歴として保ち、AI に母語を帰属させない。独立したレビューの不在ではなく、記録で確認できないという限界を書く。
§1.458 の Nelson 氏の説明は個人の発言として読む。WTFPL の理事会最終動議の理由は `board-decisions.md` §8.1 へ当て、委員会の推奨へ戻さない。
§1.472 の英語の理由要約の不足は、観測日を残した追記で REVIEWERS の対照表へ接続する。要約の作成と外部への投稿・審査の完了を区別する。

節の形は `review-readings-2.md` と同じ。読了は `record_read.py`（論点の無い会話は `--log-only`・`--start` は census の
会話の始まりの日付で、違えば道具が止まる）。register・against・errata に効く点は読んだ人が自分で書く（against の新しい行は
`against-2.md` の末尾へ）。本文への種は 1c へ送る。

## Constraints

- 節番号は 節 1.450 からの帯の中で使う。他の帯と重なると Check 500 が RED にする。
- 逐語の引用は `rounds/` か入口の manifest で解決できる形で置く（Check 472n / 476）。

## Change impact

- 節を足しても他の文書の数は動かない。読了の数（AS-OF・READ-THREADS）は `record_read.py` が直す。
- §1.455 は、同じ通にある FAQ 計画と前文への懸念を併読する。前文を避ける見解から、外部解説一般を避けたとは導かない（2026-12-01 訂正）。

## Audience-specific notes

- **審査者**: `REVIEWERS.md` → `review-readings.md` の末尾から辿る。
- **AI / 後任**: 帯の外の番号を使わない。1,000 行に近づいたら次の file へ分ける。

## 2026-11-30 — 免責の書体と法的な顕著性

大文字の箇所という観察と、法的な conspicuousness の充足の評価を分けた。Washington RCW 62A.1-201(b)(10) の事情全体・合理的な読み手・裁判所の判断という基準を参照し、適用法と実際の表示が未評価であることを明示する。凍結した ACD 本文は変えない。
