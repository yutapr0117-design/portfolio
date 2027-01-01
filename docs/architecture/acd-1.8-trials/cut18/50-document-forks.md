# §10.5　ライセンス文書の改変名の制限を配布ソフトウェアの名称から切り離す

[1.8 草案 §10.5・L594–610](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L594-L610) · ACD-CUT18-50 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[新規基準 1・再利用性](https://opensource.org/licenses/review-process) / [新規基準 8・本文の完結性](https://opensource.org/licenses/review-process) / [OSD 9・他のソフトウェア](https://opensource.org/osd)

## 読みが分かれる点

配布するソフトにライセンス本文を含めたとき、改変文書の名称制限がソフトや隣接ファイルの名前にも掛かるように読まれると再利用をためらわせる。

## 提案

制限の主語を改変した文書の配布名・識別子に限定し、整形、翻訳、再符号化と管理者の新版を区別する。§10.7 と連動させる。

## 境界事例

A package keeps its product name and carries an unchanged copy plus a marked translation. A separately edited licence distributed under a reserved identifier is different. No project renaming follows from §10.5.

## 採否と受け手への影響

名称の部分一致による禁止は改変した文書には残る。翻訳で英語優先の表示を欠けば例外から外れ得る。管理者の新版を既存の Work に自動適用しない。

## 試作用差分

本文 5,249 → 5,234 語（-15）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -593,19 +593,17 @@

-  10.5 Anyone may copy and distribute this text verbatim. Anyone may freely
-       modify this text. Modified texts may be distributed under any name and
-       identifier, but never under a name containing "Autonomous Commons
-       Dedication" or an identifier containing "ACD-" followed by a digit or
-       containing "Autonomous-Commons-Dedication", in each case regardless of
-       case. Line breaks, indentation and markup are not modifications. The
-       following are not modified texts and anyone may distribute them:
-
-       (a)  a translation identified as such and stating that the English text
-            prevails;
-
-       (b)  a re-encoding identified as such and leaving the words unchanged;
-            and
-
-       (c)  a new version that the Steward publishes under a version number and
-            identifier that no earlier text published by the Steward or a former
-            Steward, other than a draft identified as such, has borne.
+  10.5 Anyone may copy and distribute this text verbatim and may freely modify
+       it. Anyone may distribute a modified text, provided its own name does
+       not contain "Autonomous Commons Dedication" and its identifier contains
+       neither "ACD-" followed by a digit nor "Autonomous-Commons-Dedication",
+       regardless of case. Line breaks, indentation and markup do not count as
+       modifications. The following do not count as modifications and anyone
+       may distribute them:
+
+       (a)  a labelled translation stating that the English text prevails;
+
+       (b)  a labelled re-encoding preserving the words; and
+
+       (c)  a new version the Steward publishes with a version number and
+            identifier that no earlier text published by that or a former
+            Steward has borne, ignoring texts identified as drafts.

```
