# 1.8 §10.5 案　翻訳に原版の表示を求める範囲を文書の例外内に限る

採決前の文案。[新規基準4・8](https://opensource.org/licenses/review-process) に関する内部検討用。法律家による審査は受けていない。

## 読みが分かれる理由

§9.3 が英語優先を定めても、訳した版を特定できなければ比較先が決まらない。§10.5(a) で訳を改変版扱いから除く際の条件として試す。

## 差分

[1.8 main L602–603](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L602-L603) を基準とする。本文は +4 語で計 5253 語。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -600,6 +600,6 @@
        following are not modified texts and anyone may distribute them:

-       (a)  a translation identified as such and stating that the English text
-            prevails;
+       (a)  a translation identified as such, stating that the English text
+            prevails and identifying the version translated;

        (b)  a re-encoding identified as such and leaving the words unchanged;
```

## 反例と採否

1.6 の訳を 1.8 と並べて独立配布するとき、英語優先だけを掲げた訳と、原版 1.6 も明記した訳を比較する。英語正文の配布や Work の再配布には追加しない。

**受け手と献呈者への影響**　版を書かなかった翻訳者は文書の例外を使えなくなり得る。既存訳の流通への影響が大きい場合、採用案内への推奨に留める。OSI が求める認証翻訳の有無を決める条でもない。

## 別の草案との照合

[#22414 L596–597](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L596-L597) でも同じ語句を一か所置き換えられる。そちらの本文は変更後 5173 語。いずれも区切り線より下の空白区切りで単独適用した値。別案との併用時は再確認する。

関連条文　[1.8 main L502–503](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L502-L503) · [1.8 main L616–619](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L616-L619)

作成　OpenAI Codex（ChatGPT） · AI-generated
