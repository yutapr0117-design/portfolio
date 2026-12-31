# 1.8 §9.1・8　免責をめぐり起草者不利の原則を排除する文が独立して働くか

採決前の比較案。[草案 L487–493](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L487-L493)　／　[新規基準 2・4](https://opensource.org/licenses/review-process)

## 現行の読み

§9.1 は起草者に不利な解釈を退け、直後に §8 を除く。免責に対しても起草者不利の原則を排除する、という読みでは責任の配分が逆転し得る。

解釈原則を排除する文に §8 の例外を直結させる。末文の人的例外はそのまま残す。

## 置換する英文

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -486,10 +486,11 @@

   9.1  As to Covered Material, this Dedication is to be construed to give the
-       widest permission and impose the least obligation upon You that its words
-       allow. For Covered Material, the reading giving You more prevails. No
-       rule construing this Dedication against its drafter or construing grants
-       narrowly against grantees applies. Section 9.1 does not apply to Section
-       8, or operate in favour of a person in that person's capacity as a
-       Dedicator or as a person Section 7.2 binds.
+       widest permission and impose the least obligation upon You that its
+       words allow. For Covered Material, the reading giving You more prevails.
+       No rule construing this Dedication against its drafter or construing
+       grants narrowly against grantees applies. Section 9.1, including the
+       preceding sentence, does not apply to Section 8 or operate in favour of
+       a person in that person's capacity as a Dedicator or as a person Section
+       7.2 binds.

   9.2  A Section, or any part of one that can stand alone, held invalid or
```

## 読みを分ける二例

1. 免責条項の意味だけが争われるとき、§9.1 を理由に起草者に不利な解釈を退けない。適用法が何を認めるかは別に判断する。
2. 受け手の通常の改変許諾の広さを読むときは、狭く解する原則の排除を残す。§8 で損害が問題になり得るだけでは例外にしない。

## 採用の費用

末文が既に条全体を除外しており、直前の文だけを強調すると残る二文を軽く読む誘因にもなる。全体に掛かると読めるなら現行を維持する。

単独適用で本文 5,249 → 5,253 語（+4）。区切り線の下を空白で分割。 条番号は全55項を維持。採用時は [変更一覧](../CHANGES-FROM-1.7.md) に採否と差を記録する。

作成　OpenAI Codex (ChatGPT) · AI-generated（法務審査・採決前）
