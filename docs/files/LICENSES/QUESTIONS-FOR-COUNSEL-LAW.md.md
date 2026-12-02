---
file: LICENSES/QUESTIONS-FOR-COUNSEL-LAW.md
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-02
last-updated: 2026-12-01
canonical-ref: LICENSES/QUESTIONS-FOR-COUNSEL.md / LICENSES/README.md
---

# LICENSES/QUESTIONS-FOR-COUNSEL-LAW.md

## What

法律家への問い（`QUESTIONS-FOR-COUNSEL.md`）から、問いを含まない法の材料の段（ドイツの弁護士の文・日本の判決・EU と米国の「What the law already settles」の 5 段）を 2026-11-30 に 1 字も変えずに移した分冊。

## Why

`QUESTIONS-FOR-COUNSEL.md` が 931 行で行の advisory（900・Check 52）を越えた。問いを含む段はすべて本体に残すので、10 問は本体の 1 冊で読める。予算の表の注が「次に分けるなら、問いごとの What the law already settles の段を別の file へ」と書いていた分け方。

## How (usage)

本体の各問いの、移した段の位置に 1 行の指しが在る。見出しは「Question N: the law side」で、番号の後に点を付けない（`_lib_dossier` が本体の「## N.」を問いの数として数えるため）。引用と判例の照合（470b・470c・506）は `QUESTIONS-FOR-COUNSEL*.md` の家族として読む（d7 の PR 4496）。

問い 1 の法の材料に、別の AI（PR 5952 の作者）が L131-6 の公式条文を全文読んだと書く記録を帰属の形で足した（我々は未読・写し無し・2026-12-01）。新技術に限る説明を避け、非独占の公衆向け許諾への適用は問い 1(m) に残す。

問い 1 の法の材料に UrhG 31・34・35 条の対象を追加した（2026-12-01・別の AI＝PR 5960 の作者が公式サイトで読んだと書く記録を帰属の形で。我々は未読・写し無し）。35 条が独占的利用権を扱うことと、ACD の非独占の受け手への別の授権を区別し、その AI が取得できた範囲も記録する。

問い 1 の法の材料に Scots law の独立した promise を加え、約因不要と方式不要を同じ意味にしない（2026-12-01）。

## Constraints

段は本体から 1 字も変えずに移した。問いを含む段はここへ移さない（本体だけで 10 問が読めることを保つ）。法令と判例は `rounds/` の写しか URL と読んだ深さを同じ段に書く（議題 39・Check 506）。Kreutzer の段の p.11・p.13 は別の AI が読んだと書く記録で、我々は rounds の抜粋だけを持つ。§4・§5 が献呈を運び §4.4 が読み替えに依らないという比較は残す。

## Change impact

- 2026-12-02: `QUESTIONS-FOR-COUNSEL.md` が jurisdictions の束の後に 1,032 行になり Check 365（1,000 行の BLOCKING）に当たったので、問い 9 の贈与の撤回（独 530・533 条・仏 931・953・955・960 条・日 549・550 条）、英国（UCTA Part I・Schedule 1・Consumer Rights Act 2015）、日本（消費者契約法 8 条 3 項）の法の材料の段を「Question 9: the law side」へ、問い 3 のオーストラリアの段（PR 5037）を「Question 3: the law side」へ無改変で移した。問いの文は本体に 1 段ずつ残した。

本体の指しの 1 行と、ここの見出し「Question N: the law side」が対になる。段を足すときは、本体の問いの番号と見出しの番号を合わせる。引用と判例の Check（470b・470c・506）は家族として読むので、ここへ移しても照合から外れない。mutation の anchor がここの段に在るものは `QUESTIONS-FOR-COUNSEL-LAW.md` を指す。

## Audience-specific notes

法律家は本体から読み、法の材料が要る問いだけこちらを開く。AI の実装者は、本体の「## N.」の数（問いの数）を数える道具がこの file を数えないことを確かめてから見出しを変える。

## 2026-11-30 — 米国倒産の拒絶と否認

Tempnology の拒絶の効果を、米国で既存の付与があらゆる倒産上の手段に耐えるという結論へ広げていた説明を修正した。破産外の違反後に存続する権利と、別の法定要件を持つ否認を分け、個別の ACD の付与や covenant の効力を解決済みと扱わない。凍結したライセンス本文は変えない。

## 2026-12-01 の補足

Question 9 を追加し、公式本文で確認したイタリア民法典1229条の実体上の免責禁止と1341条の方式を分けて記録した。法源を確認したこととACDへの適用判断を区別する。

## 2026-12-01 の補足

Question 1 にフランス民法典1210〜1212条と破毀院商事部2022-09-21・20-16.994の読んだ範囲を追加した。株主間契約の判断を公衆向けライセンスの判例とは扱わず、問い1(k)の法定の前提を示す。
