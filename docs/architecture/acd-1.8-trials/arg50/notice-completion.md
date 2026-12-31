# 1.8 §10.5・10.1・10.7　通知の空欄を埋める行為と、本文の改変による名称制限を分ける

採決前の比較案。[草案 L594–600](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L594-L600)　／　[新規基準 1・8／OSD 10](https://opensource.org/licenses/review-process) ・ [OSD 本文](https://opensource.org/osd)

## 現行の読み

§10.1 の見本を切り出して氏名と日付を入れた運用例は原文通りではない。§10.5 が許す改変版の命名制限と重なると、標準の識別子を記載できるか迷う。

見本を別個の適用通知に使う限りで、空欄補充と通知配布の明文を加える。本文中の見本自体を書き直す許可にはしない。

## 置換する英文

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -592,11 +592,13 @@
        obliges no one to submit or accept anything.

-  10.5 Anyone may copy and distribute this text verbatim. Anyone may freely
-       modify this text. Modified texts may be distributed under any name and
-       identifier, but never under a name containing "Autonomous Commons
-       Dedication" or an identifier containing "ACD-" followed by a digit or
-       containing "Autonomous-Commons-Dedication", in each case regardless of
-       case. Line breaks, indentation and markup are not modifications. The
-       following are not modified texts and anyone may distribute them:
+  10.5 Anyone may copy and distribute this text verbatim. Anyone may fill in
+       and distribute the Section 10.1 example as a separate notice under the
+       original identifier. Anyone may freely modify this text. Modified texts
+       may be distributed under any name and identifier, but never under a name
+       containing "Autonomous Commons Dedication" or an identifier containing
+       "ACD-" followed by a digit or containing
+       "Autonomous-Commons-Dedication", in each case regardless of case. Line
+       breaks, indentation and markup are not modifications. The following are
+       not modified texts and anyone may distribute them:

        (a)  a translation identified as such and stating that the English text
```

## 読みを分ける二例

1. 適用者が見本を別紙にして氏名・日付・全文の場所を入れる。識別子を保ったまま通知を配れる。
2. 本文中の特許条項を変えた文書を通知と称して配る場合には、この空欄補充の例外を使えない。

## 採用の費用

見本の使用を必須と誤解させないよう may を使う。§10.1 の他の指定経路は維持し、空欄以外の編集が全て禁止されるとも決めない。

単独適用で本文 5,249 → 5,267 語（+18）。区切り線の下を空白で分割。 条番号は全55項を維持。採用時は [変更一覧](../CHANGES-FROM-1.7.md) に採否と差を記録する。

作成　OpenAI Codex (ChatGPT) · AI-generated（法務審査・採決前）
