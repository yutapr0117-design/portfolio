# §8.2(c)　法令上必要な援助の範囲を免責例外で切り分ける

[1.8 試案 §8.2(c) L477–478](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L477-L478) ／ [新規基準 2・3](https://opensource.org/licenses/review-process) ／ 採決前の比較案。適用中の版、提出対象、採決記録は変えない。

一件の訴訟で義務的な証拠提出と任意の支援が並ぶ場合に、as が手続全体に掛かる読みを避けたい。これは §8.2 の責任制限の境界で、違反の成否は先に各誓約で決める。

## 原文と置換候補

> other than as the law requires, authorising or assisting another person to

↓

> except to the extent required by law, authorising or assisting another person to

## 境界を分ける事例

- 命令が指定した記録の提出について、その必要範囲だけを (c) 前段の対象から除く。§8.2(a)(b) は残る。
- 同じ日に任意に提供した権利行使費用は、命令だけでは外れない。別途 §2.5 違反が成立することを要する。

## 採用の代償と原文を残す理由

受け手は強制部分につきこの例外に頼れない。従前の as に同じ量的限定を読むなら文章を長くする利益は小さい。

## 本文への差分

基準 9b8e203b5d。区切り線より下の空白区切りで 5249 → 5250 語（+1）。単独適用で計測。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -474,8 +474,9 @@

        (b)  any other liability that the law does not permit to be limited; or

-       (c)  liability for asserting a claim or exercising a right, or, other
-            than as the law requires, authorising or assisting another person to
+       (c)  liability for asserting a claim or exercising a right, or, except
+            to the extent required by law, authorising or assisting another
+            person to
             do either, in breach of Section 2.5, 5.1, 5.2, 5.3, or 5.6, or for a
             breach of a covenant in Section 3.1, 5.1, or 7.5.

```

OpenAI Codex (ChatGPT) · AI-generated
