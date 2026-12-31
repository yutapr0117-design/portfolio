# ACD 1.8 試案　§9.3 翻訳に存在しない条項も英語原文で判断することを示す

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L502-L503) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L618-L620) · [新規基準8](https://opensource.org/licenses/review-process)

## 争点

訳文と英文の積極的な矛盾がなく、訳文から一段落だけ抜けた場合に prevails が働くかが問題になります。省略を別版への選択にしない案です。

## 英文案（本文 +6 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -500,6 +500,7 @@
        The rest remains fully effective everywhere.

-  9.3  This Dedication specifies neither governing law nor forum. This English
-       text prevails over translations.
+  9.3  This Dedication specifies neither governing law nor forum. This
+       English text prevails over translations, including where they omit a
+       provision.

 10. APPLYING THIS DEDICATION, AND THIS TEXT
```

## 採否を分ける例

誤訳で条件が増えた場合と、特許許諾が丸ごと脱落した場合の両方で英語原文を参照する。要約を §10.5(a) の翻訳と認める判断は含めない。

## 残る負担・限界

英語を読めない利用者には原文を確認する負担が残る。翻訳を配る際の表示要件を別途満たす必要がある。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。
