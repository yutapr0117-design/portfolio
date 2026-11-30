---
file: LICENSES/ACD-1.4.clause-reference.md
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/ACD-1.4.txt / LICENSES/ACD-1.0.clause-reference.md / LICENSES/ACD-1.4-CHANGELIST.md
---

# LICENSES/ACD-1.4.clause-reference.md

## What

確定した ACD-1.4（2026-11-23 に凍結・このリポジトリに適用している版）の逐条リファレンスの前半（§0 と §1〜§8）。各条について「何を定めるか」と「なぜ必要か / 無いとどうなるか」を 1 行ずつ書き、1.0 と番号が違う条には 1.0 の番号を添える。§9〜§16 は 2026-11-30 に `ACD-1.4.clause-reference-2.md` へ 1 字も変えずに移した（byte の advisory を越えたため）。草案の段階で書き、確定の日に名前から -DRAFT を外した。

## Why

`ACD-1.0.clause-reference.md` は 1.0 の番号と中身で書かれている。提出の版が 1.4 になると、入口が紹介する逐条が提出する本文と食い違う。Check 460(c) はその申告を `ACD-1.0.txt` と照合するので、機械はこの食い違いを見ない。そこで草案の段階で 1.4 について書き直しておく。

## How

節ごとに書き手と、1.4 の本文に当てる照合役を置いた workflow で作り、そのあと portfolio-00 が挙げた「1.0 の表から引き継ぐと誤る説明」を該当する節に当てた。引用は草案の本文に逐語で在ることを機械で確かめた。

## Constraints

- 本文が勝つ。齟齬があれば本文に合わせてこの file を直す。
- 法的効果を確立したものとして書かない。記録が開いた問いとするものは開いたまま書く。
- 1.0 の逐条リファレンスは凍結版の説明として残し、こちらで上書きしない。

## Change impact

- 1.4 の本文は凍結されているので、行を直すのは読みの誤りを見つけたときと、後から見つかった errata を条の行に足すとき（範囲が 1.4 を含む errata は「欠陥（errata EN）」と次版の草案での扱いを足す・Check 464b・2026-11-30 から）。写すときは errata の題・記述・重さ・逆側の 4 つを当てる。
- 入口（submission.md・REVIEWERS.md・README.md・QUESTION-INDEX.md）は 2026-11-23（PR 3959）からこの file を指す。§9〜§16 の行を名指す参照は `-2.md` を指す。
- 1.5 を確定してこのリポジトリに適用する日には、464b が読む版も 1.5 の逐条へ移る（`LICENSE` の SPDX-License-Identifier の行から導く —— APPLIED_ID と同じ導き方）。

## Audience-specific notes

- **ai**: 条文を変えたら、この file の該当する行と「（1.0 の §x.y）」の対応を確かめる。
- **human (新卒)**: 条番号が分かっているときは、本文の前にこの表を引くと条の目的が先に分かる。
- **監査人**: 各行の errata と T の番号から、変更の理由の一次記録へたどれる。
- **第三者全般**: 読みの記録であって、法律家の判断ではない。
