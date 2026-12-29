---
file: .github/scripts/_lib_draft_quotes.py
audience: ai, 監査人
last-updated: 2026-12-29
canonical-ref: .github/scripts/checks_license_draft.py（Check 468b）/ LICENSES/CHANGES-ACD-1.7.txt
---

# .github/scripts/_lib_draft_quotes.py

## What

草案の冒頭の変更の一覧が引く文が、本文に在るかを照らす（Check 468b の本体）。

## Why

1.7 から、変更の一覧は出す版（ACD-1.4）と最終の本文の差を条ごとに書き、出す版の字も引用符で引く（議題 173）。前の形は、旧文を直前の語（*in place of* など）だけで見分けていて、出す版の字の引用が赤くなった。引用符を外せば通るが、逐語かどうかが読めなくなる。

## How

比較元の版と条を文頭で明示して直接引く場合は、その条を先に照らす。たとえば 1.7-8 の `ACD-1.4 Section 8.4 reached` と `Section 5.2 of ACD-1.4 said` で番号を入れ替えると、語が草案や同じ項の別の条に残っていても、両方を検出する。

それ以外で引く文が草案の本文に無いとき、一覧の題が名乗る版（*CHANGES FROM ACD-1.4*）の凍結した本文に当てる。通すのは、引用の在る文がその版を名指すか、項の頭の `[ACD-1.4 Section …]` の条にその字が在るとき。文の頭に置いて大文字にした引用は、同じ字と読む。

## Constraints

単一の条を主語とする定型の報告文で、最初の引用だけをその条に限る。複数の条、逆接、括弧付き小項目などの複雑な出典は従来の照合に残す。文意の正しさは読み手が判断する。題が版を名乗らない冊では、この道は開かない。

## Change impact

`checks_license_draft.py` の Check 468b が呼ぶ。自己検査は Check 489 の表が回す。

## Audience-specific notes

- **AI**: 赤くなったら、まず引用の字が出す版の本文に逐語で在るかを見る。在れば、項の頭の条の番号が足りない。
- **監査人**: 出す版に在って消えた字を、新しい字として引く誤りは、条件に当たれば通る。
