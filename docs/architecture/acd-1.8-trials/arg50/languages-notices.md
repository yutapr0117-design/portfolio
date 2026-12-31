# 1.8 §9.3・10.2　英語正文の優先が、対象を特定する現地語の通知まで失効させるか

採決前の比較案。[草案 L502–503](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L502-L503)　／　[新規基準 1・4／OSD 5](https://opensource.org/licenses/review-process) ・ [OSD 本文](https://opensource.org/osd)

## 現行の読み

英語本文の訳と、現地語で独自に書いた対象指定は別の文書である。ひとつのページに同居したとき、translations の範囲を広く読むと対象ファイル名を示す記載まで無視し得る。

英語優先の対象を本献呈の翻訳に限定し、現地語通知は §§10.1–10.2 に従い判定する。

## 置換する英文

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -501,5 +501,5 @@

   9.3  This Dedication specifies neither governing law nor forum. This English
-       text prevails over translations.
+       text prevails over translations of this Dedication.

 10. APPLYING THIS DEDICATION, AND THIS TEXT
```

## 読みを分ける二例

1. 日本語の適用通知が対象と版を特定し、英訳がない。言語だけを理由にその指定を無視しない。
2. 同じページに置かれた日本語訳が英語本文にない用途制限を足しても、本献呈の訳文として英語本文に優先しない。

## 採用の費用

二言語の通知が異なるファイルを指す場合の優先までは決めない。翻訳と独立した条件提示の識別は引き続き必要。

単独適用で本文 5,249 → 5,252 語（+3）。区切り線の下を空白で分割。 条番号は全55項を維持。採用時は [変更一覧](../CHANGES-FROM-1.7.md) に採否と差を記録する。

作成　OpenAI Codex (ChatGPT) · AI-generated（法務審査・採決前）
