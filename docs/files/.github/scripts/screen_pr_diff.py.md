---
file: .github/scripts/screen_pr_diff.py
audience: ai, human, auditors
last-updated: 2026-12-04
canonical-ref: .github/scripts/paraphrase_sheet.py (言い換えの照合・この道具が拾わない型) / LICENSES/rounds/ (照らす写し)
---

# .github/scripts/screen_pr_diff.py

## What

別の AI の PR の差分を、束ねる前に選り分ける道具。判定はせず旗を出す: リンクの包みだけか（PURE / CHANGED）・引用がリンク先の行に在るか（NOT-AT-LINE）・その行が他人の引用か（QUOTED>）と直前の `From:`・消えた逐語（Q-）・写しに無い逐語の追加（Q+?）・消えた不利な文（ADV-）と役の語（ROLE-）・消えた数（NUM-）・消えた太字の句（BOLD-・結論の文が多い）・リンクの近くの「X 氏」とリンク先の From: の食い違い（WHO?）・足した文の版を名乗らない §N.M で、1.0・提出対象・適用の版の本文で条の頭の語が違うもの（SEC?）。

## Why

別の AI の PR は 1 日に数十〜百本来て、不利な事実の文を落とす・他人の通の中の引用へ結ぶ・逐語を言い換える型が繰り返し入っていた。採掘（bc76ee）が 2026-12-03〜04 に 120 本ほどを束ねたときの手の版で 7073・7077・7080（他人の通の中の引用へ結ぶ）と 7192（逐語の消え）を拾った。手の版は scratch に在り、統合・ドシエ・採掘が別々に書き直していたので repo に置いた。

## How (usage)

```bash
python3 .github/scripts/screen_pr_diff.py 7192 7193      # gh pr diff で取って照らす（写しは今の checkout）
python3 .github/scripts/screen_pr_diff.py --diff a.diff  # 保存した差分を照らす
python3 .github/scripts/screen_pr_diff.py --self-test    # 合成の差分と写しで 15 対照（Check 489 の表）
```

## Constraints

- 旗は目印で、正否は現物（rounds/ の写し・本文）に当てて決める。旗の無い PR が正しいとは言わない（言い換えで但し書きを落とす型は拾わない —— それは paraphrase_sheet.py の表で当てる）。
- Check にはしない（精度が出ない・ADV- / ROLE- は語の有無だけを見る）。
- BOLD- と WHO? は採掘の実例で足した（2026-12-04）: 7123 の「**両方が我々に当たる。**」（不利の結論で ADV- の語を持たない）を BOLD- が拾う。WHO? は表の行か、差分の直前の文脈 3 行とリンクの前に「X 氏」が在るときだけ照らす —— 上の段落の名を「氏は」で受ける形（7073）は差分から決められない。
- 実物で再現を確かめた: 7192 で Q-（"the terms apply in full whether or not a copy …" の消え）、7077 で QUOTED>（Perens 氏の通の中の `>` 引用の行）。

- SEC?（2026-12-04・採掘の #7370 / #7371）: 1.5 を適用した後、版を名乗らない「§2.2」「§4.3」が 1.4 の番号でだけ合い、1.5 で読むと別の条を指す行が他の AI の PR に続いた。足した文に版の名（ACD-x.y・「1.x 草案」）が無いとき、1.0・提出対象・適用の版の本文で条の頭の 6 語を並べ、版で違えば旗にする。どの版でも同じ頭の条は旗にしない。前の文が版を名乗る形（「ACD-1.4 §4.2 は …。§5.2 には …」）も旗に出る（文の単位で見るため・目印として読む）。

## Change impact

旗の語（ADVERSE・ROLE の正規表現）を変えたら自己検査の対照も直す。

## Audience-specific notes

- 統合・ドシエ・採掘: 束ねる前に新着の PR 番号を並べて回し、旗の出た PR の差分だけを現物に当てる。
