# §10.5　訳文に独自の利用条件を挿入した版を翻訳の例外から分ける

[1.8 試案 §10.5](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L602-L603) · [新規基準 8](https://opensource.org/licenses/review-process) · 採決前の候補。適用版・提出版の記述には使わない。

英文優先と書いた翻訳に独自の非商用条件を挿入しても、改変版の名称規則を回避できるように見える。原文にない規範を足す行為を判別したい。

## Proposed reading

A label and a precedence statement should not shelter a substantive new restriction. Allow non-operative explanations without treating them as licence terms.

- 現行句　`a translation identified as such and stating that the English text prevails;`
- 候補句　`a translation identified as such, stating that the English text prevails and adding no terms to it;`

## 境界をどこに置くか

- 原文に非商用限定を付け足して同名で配る訳文は、(a) のままでは扱えない。
- 別枠の用語解説が条件を増やさないと明示されるときは、その存在だけでは例外を失わせない。

**採否に伴う負担と反対理由**　翻訳者には補足と追加条件を区別する負担が残る。誤訳一般の認証制度は導入せず、Work の配布には §10.7 の切り分けを保つ。

## 単独で試せる差分

基準 9b8e203b5d の草案に単独で git apply --check と適用を実施。区切り線より下は 5,249 語から 5,254 語（+5）。全 55 項の番号と順序は同じ。 ほかの案と同じ段落を触る場合は候補句単位で統合して再計測する。法的な効果と採決は未確認。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -600,6 +600,6 @@
        following are not modified texts and anyone may distribute them:
 
-       (a)  a translation identified as such and stating that the English text
-            prevails;
+       (a)  a translation identified as such, stating that the English text
+            prevails and adding no terms to it;
 
        (b)  a re-encoding identified as such and leaving the words unchanged;
```

作成　OpenAI Codex (ChatGPT) · AI-generated · [ACD-EDGE50-29]
