---
file: LICENSES/QUESTIONS-FOR-COUNSEL-LAW.md
audience: ai, human (新卒), 監査人, 第三者全般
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

問い 1 の法の材料に Scots law の独立した promise を加え、約因不要と方式不要を同じ意味にしない（2026-12-01）。判決と法令は別の AI（PR 5991 の作者）が読んだと書く記録で、我々は写しを持たない。

## Constraints

段は本体から 1 字も変えずに移した。問いを含む段はここへ移さない（本体だけで 10 問が読めることを保つ）。法令と判例は `rounds/` の写しか URL と読んだ深さを同じ段に書く（議題 39・Check 506）。Kreutzer の段の p.11・p.13 は別の AI が読んだと書く記録で、我々は rounds の抜粋だけを持つ。§4・§5 が献呈を運び §4.4 が読み替えに依らないという比較は残す。

## Change impact

本体の指しの 1 行と、ここの見出し「Question N: the law side」が対になる。段を足すときは、本体の問いの番号と見出しの番号を合わせる。引用と判例の Check（470b・470c・506）は家族として読むので、ここへ移しても照合から外れない。mutation の anchor がここの段に在るものは `QUESTIONS-FOR-COUNSEL-LAW.md` を指す。

## Audience-specific notes

法律家は本体から読み、法の材料が要る問いだけこちらを開く。AI の実装者は、本体の「## N.」の数（問いの数）を数える道具がこの file を数えないことを確かめてから見出しを変える。

## 2026-12-01 の補足

Question 9 を追加し、別の AI（PR 5992 の作者）が公式本文で読んだと書くイタリア民法典1229条の実体上の免責禁止と1341条の方式を分けて記録した（我々は写しを持たず未読）。その AI の法源の読みと ACD への適用判断を区別する。

Question 1 にフランス民法典1210〜1212条と破毀院商事部2022-09-21・20-16.994を、別の AI（PR 5993 の作者）が読んだと書く範囲として帰属の形で追加した（我々は rounds/ に写しを持たず未読）。株主間契約の判断を公衆向けライセンスの判例とは扱わず、問い1(k)の法定の前提を示す。

## 2026-12-02 の補足

Question 1 に DSM 指令第 3 章（18〜23 条）の段を置いた。別の AI（Muse）の PR 6114 が Question 6（TDM）の側に足したものを、報酬請求と撤回の問い 1 (k)・(n) の側へ移した。条文と前文の語は Muse が読んだと書くもので、我々の指令の写しは第 3 章を含まない（CELEX:32019L0790 を同じ段に置く）。

Question 1 の L131-3 の段の後に、CPI L121-4 の 2 段（実務解説が cession を広く読むこと・破毀院 1991・1993 年の判断）を置いた。別の AI（Muse）の PR 6235 の段で、束では全体が衝突で落ちていた。読んだ・逐語で照らしたというのは Muse の報告で、我々は頁も判決も取得していない。Deshoulières の URL は slug が RGPD の記事の形で題と合わず、未確認と書いた。

Question 1 の Kreutzer の段の後に、ドイツの実演家（UrhG 79 条 2a 項・79b 条）の段を置いた。別の AI（Muse）の PR 6249 の段で、束では全体が衝突で落ちていた。条文・Drucksache を読んだというのは Muse の報告で、我々の写しに 79・79b 条と両 Drucksache は無い。rewis.io の URL は示されていない。格付けは review-responses-meta の Q16 追記 2（帰属つき）を指す。
