---
file: LICENSES/CHANGES-ACD-1.5.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/ACD-1.5-DRAFT.txt (草案の本文と状態) / LICENSES/ACD-1.5-CHANGELIST.md (各変更の理由・日本語)
---

# LICENSES/CHANGES-ACD-1.5.txt

## What

1.5 草案の ACD-1.4 からの変更の一覧（英文・80 桁・Dedication の本文ではない）。全体の述べ直しを語数の増減つきの
箇条にし、その後に「ACD-1.4: N words, M clauses. This draft: N words, M clauses.」の要約を置く。さらに、既知の効果の差を
番号つきで列挙する。この効果の一覧は手で保つもので、各項に語数を割り当てず、効果の差を尽くしたものとも宣言しない。

## Why

この別ファイルの形式は、1.4 草案の変更一覧を 2026-11-20 に冒頭（区切りの線より上）から移した時に始まった。試作のたびに伸び、草案が Check 365 の 1,000 行に当たり続けた（11-20 だけで
3 回詰めた・1c）。確定の日に一覧は版の本文から外れる（凍結の対象は本文）ので、草案の外へ出しても失うものは「1 ファイルで読める」
ことだけで、草案の冒頭が名を指す（案 A・1c と 9b の合意）。名を `ACD-*.txt` の形にしないのは、版の本文を探す glob（11 か所）に
当たらないため。

## How

Check と道具は `_lib_draft_counts.with_changes()` を通して、この一覧を草案の冒頭のもとの位置（状態の箇条の後・「Still open in this
draft」の前）へ戻した文として読む。だから 468n（箇条ごとの語数）・468b（一覧が引く文が本文に在る）・468i（errata の番号）・
468f・498 (k)・502 は、一覧を組み込んだ文を読む。1.5 は条番号を総替えしているため、語数の照合は述べ直しの箇条と
対応表で全体を照らす。番号つきの効果の差を加えた件数や内容の正しさを、その語数照合が証明するわけではない。

## Constraints

80 桁・ASCII（草案と同じ規則を 468 が見る）。一覧を読む mutation は `mutation_samples_common.CURRENT_CHANGES` を file にする。

## Change impact

版を確定する `prepare_version_freeze.py` は、この一覧をその版の CHANGELIST の付録へ逐語で保存し、このファイルを
付録への案内に替える。次版の一覧も `CHANGES-ACD-<次版>.txt` として草案の外へ作り、次版の草案冒頭はその所在を指す。

## Audience-specific notes

- **監査人**: 草案（ACD-1.5-DRAFT.txt）の冒頭がこのファイルの名を書いている。
