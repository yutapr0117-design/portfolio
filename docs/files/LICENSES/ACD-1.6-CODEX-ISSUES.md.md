---
file: LICENSES/ACD-1.6-CODEX-ISSUES.md
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-SEVENTH-CLARITY-TRIAL.md / LICENSES/ACD-1.6-CHANGELIST-4.md
---

# LICENSES/ACD-1.6-CODEX-ISSUES.md

## What

Codex が出した 1.6・1.7 向けの issue 33 本（9051〜9081・9111〜9179）の題と本文を、1 issue 1 行で写した表。各行は、問いを移した先（試作の 7 冊目の §262〜§288、または冊の頭の比べの段）を名指す。

## Why

オーナーの依頼「Issue を常に 0」（議題 110）と、議題 129 (b)（issue を 1.7 の作業場の発議まで開けておく）が食い違っていた。議題 135（2026-12-21・5/0/0）で、問いの文をこの表へ移してから閉じることにした。7 冊目は 743 行で Check 454 の 800 行に近いので、表は別の冊に置いた（統合の決定）。名に 1.7 を入れないのは、作業中の版の名を名乗ると版の地図が替わるため（Check 470）。

## How

行ごとに issue 番号・写した時点の updatedAt・型（問い / 作業の依頼）・移した先・題と本文の逐語。本文の `#N` は `N` にした（Check 460 (k)）。

## Constraints

- 問いの答えと試作の採否は決めていない。採否は 1.7 の作業場の最初の作業で、1.7 の CHANGELIST の全数の表がこの 33 行を全部取り込む。
- 行の文は写した時点の issue の文で、後から直さない。閉じた後に issue が動けば、updatedAt と比べて分かる。

## Change impact

- 1.7 の作業場を開く PR は、この表を全数の表へ取り込み、取り込んだことをこの冊の冒頭に 1 行で書く。

## Audience-specific notes

- **ai**: 閉じた issue を開け直さずに中身を読むには、この表から入る。節の側の逐語は 7 冊目に在る。
- **human (新卒)**: 「型」の列で、問いを持つ issue と、比べを頼んだ issue を分けて読む。
- **監査人**: 統合が閉じる前に、issue と表の行を byte で照らす（議題 135 の条件 (f)）。
