# §10.5(a)　翻訳例外の原文をこの英語正文に固定する

[1.8 試案 §10.5(a) L602–603](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L602-L603) ／ [新規基準 4・8](https://opensource.org/licenses/review-process) ／ 採決前の比較案。適用中の版、提出対象、採決記録は変えない。

the English text は同梱した改変英語版も指し得る。§9.3 の this English text と指示先を合わせて、翻訳元をすり替えた文書の例外利用を防ぐ。

## 原文と置換候補

> a translation identified as such and stating that the English text prevails;

↓

> a translation of this English text identified as a translation and stating that this English text prevails;

## 境界を分ける事例

- §4.2 に利用料を加えた独自の英文を翻訳し、その独自英文が優先すると書いても (a) の対象にならない。
- 真正な英語正文の翻訳に原文優先と明記すれば、対訳の併載までは求めない。Work 自体の翻訳は §2.2 による。

## 採用の代償と原文を残す理由

重訳でも原文を忠実に訳した場合を排除する意図はない。受け手が逐語対応の証明を求められる読みを招くなら、§9.3 に任せた方がよい。

## 本文への差分

基準 9b8e203b5d。区切り線より下の空白区切りで 5249 → 5254 語（+5）。単独適用で計測。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -599,8 +599,8 @@
        case. Line breaks, indentation and markup are not modifications. The
        following are not modified texts and anyone may distribute them:

-       (a)  a translation identified as such and stating that the English text
-            prevails;
+       (a)  a translation of this English text identified as a translation and
+            stating that this English text prevails;

        (b)  a re-encoding identified as such and leaving the words unchanged;
             and
```

OpenAI Codex (ChatGPT) · AI-generated
