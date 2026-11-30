---
file: LICENSES/SUBMISSION-MATERIALS-OBJECTIONS.md
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/SUBMISSION-MATERIALS.md / LICENSES/ACD-1.0.against.md / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# LICENSES/SUBMISSION-MATERIALS-OBJECTIONS.md

## What

**`SUBMISSION-MATERIALS.md` §2「先に自分から名指すと良い反論」の表の分冊（2026-11-29 新設）。** 反論・我々の答え（事実）・所在・理由書の形の 4 列の表と、右の列の出どころの段。**送る文面ではない。**

## Why

親の文書が byte の予算（Check 495・advisory 120,000）を越え、§2 の表が全体の 3 割（約 46 KB）を占めていた。上限（160,000）の手前で分けた（教訓「肥大化は BLOCKING の手前で処理する」）。

## How

#321 の答えでは、同意手順を要件にすれば必ず OSD 10 に反するという説明を訂正した。特定技術への依存と ACD §2.3 の受諾不要を分け、免責の効力はなお未確認とする。

表の行は 1 字も変えずに移した（消した行が全部新しい file に在ることを突き合わせた）。親の §2 には同じ見出しと、申請の日に先に名指す 5 行・答えを本文の語で書く点検の 2 段と、ここへの指し先を残した。Check 474c・470b・472n・476c は `SUBMISSION-MATERIALS*.md` の家族を読む（PR 4440）。

## Constraints

- 貼れる英文を置かない（親と同じ・B14）。
- 表が引く #N の状態の印は Check 474c が照らす（家族の §2 の #N を合計し 0 件なら RED）。

## Change impact

表に行を足すときは、親の §2 の「先に名指す 5 行」と食い違わないかを見る。REFLECTION-BACKFILL の行き先は「§2 の表」ならこの file の名で書く。

## Audience-specific notes

- **オーナー**: 申請の日に先に名指すのは親の §2 の 5 行。ここは聞かれたときに引く表。
- **実装者**: 表に行を足したら、親の §2 の 5 行・register の B の行・引く #N の印（Check 474c）を同じ PR で見る。
