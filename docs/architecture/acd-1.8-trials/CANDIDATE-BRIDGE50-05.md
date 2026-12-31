# §4.2　異条件の提案に加え単純拒絶後も申込みを維持する

[1.8 試案 §4.2 L286–287](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L286-L287) ／ [OSD 7](https://opensource.org/osd) ／ 採決前の比較案。適用中の版、提出対象、採決記録は変えない。

承諾が必要な法域で、別条件の提案については定めがある。理由を付けず『拒否する』と返した利用者が後から使う場合に、個別再許諾を取り直す必要があるようにも見える。

## 原文と置換候補

> A response that proposes different terms does not end the offer.

↓

> Neither rejection nor a proposal of different terms ends the offer.

## 境界を分ける事例

- Aが昨日拒絶し、今日新たな行為で承諾する場合、申込みは残る。昨日すでに承諾済みとは扱わない。
- Bが一度も返答しない場合、権利の発生に必ず承諾が要るとは定めない。§4.2 冒頭を維持する。

## 採用の代償と原文を残す理由

拒絶によって将来の申込みまで断ち切る選択肢は狭まるが、拒絶自体を承諾にはしない。irrevocable で十分か、準拠法がこの存続を許すかが判断点になる。

## 本文への差分

基準 9b8e203b5d。区切り線より下の空白区切りで 5249 → 5249 語（0）。単独適用で計測。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -283,8 +283,8 @@
        accept the offer. The offer also binds and is made on behalf of everyone
        Section 7.2 names. It survives any transfer or the Dedicator's death or
        dissolution, and can be accepted for the full term of each right it
-       concerns, including a right on which rests a claim it concerns. A
-       response that proposes different terms does not end the offer. This
+       concerns, including a right on which rests a claim it concerns. Neither
+       rejection nor a proposal of different terms ends the offer. This
        Dedication limits no permission by field of endeavour, jurisdiction,
        purpose, scale, or any person's, group's or technology's identity.

```

OpenAI Codex (ChatGPT) · AI-generated
