---
file: LICENSES/ACD-1.0.review-readings-11.md
audience: ai, human (新卒), 監査人, 採用担当, 学術研究者, 第三者全般
last-updated: 2026-12-22
canonical-ref: LICENSES/ACD-1.0.review-readings.md / LICENSES/AS-OF.md
---

# LICENSES/ACD-1.0.review-readings-11.md

## What

採掘の記録の続き（節 1.569 から）。書き手は採掘の役（portfolio の 5 人のうち採掘）。`ACD-1.0.review-readings-10.md` の続き。

## Why

readings-10 は §1.566 を足して byte の advisory（160,000 B・Check 495）を越えた（2026-12-22）ので、肥大化の規律（BLOCKING の手前で処理する）に従って次の file に分けた。readings-10 の既存の節は動かしていない。readings-10 は閉じた記録（置き換えの訂正だけ）になる。

## How

節の形は `review-readings-2.md` と同じ。読了は `record_read.py`（論点の無い会話は `--log-only`）。register・against・errata に効く点は読んだ人が自分で書く（against の新しい行は `against-2.md` の末尾へ）。本文への種は本文役へ送る。

## Constraints

- 節番号は readings-10 の続き（節 1.569 から）。他の文書と重なると Check 500 が RED にする。
- 逐語の引用は `rounds/` か入口の manifest で解決できる形で置く（Check 472n / 476）。引用ブロックの写しから引くときは 1 行ずつ割る（行頭の > が語の間に入るため）。

## Change impact

- 節を足しても他の文書の数は動かない。読了の数（AS-OF・READ-THREADS）は `record_read.py` が直す。

## Audience-specific notes

- **審査者**: `REVIEWERS.md` → `review-readings.md` の末尾から辿る。
- **AI / 後任**: 帯の外の番号を使わない。byte の advisory（Check 495）か 800 行（Check 454）に近づいたら次の file へ分ける。
