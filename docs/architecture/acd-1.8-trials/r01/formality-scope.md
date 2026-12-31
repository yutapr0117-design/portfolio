# ACD 1.8 試案　§5.3 方式の欠缺による部分的な撤回主張にも約束を及ぼす

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L324-L326) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L160-L166) · [新規基準3](https://opensource.org/licenses/review-process)

## 争点

献呈全体を維持しつつ特許許諾だけは署名の形式がないので撤回できると主張する場合、this Dedication が文書全体だけを指す読みが残ります。

## 英文案（本文 +3 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -322,7 +322,8 @@
        information to forbid either.

-  5.3  The Dedicator covenants not to assert that, for want of consideration or
-       formality, this Dedication is revocable or ineffective. To the fullest
-       extent the law permits, the Dedicator is estopped from doing so.
+  5.3  The Dedicator covenants not to assert that lack of consideration or
+       formality makes all or part of this Dedication revocable or
+       ineffective. To the fullest extent the law permits, the Dedicator is
+       estopped from doing so.

   5.4  Sections 2.5(d) and 5.1 do not reach:
```

## 採否を分ける例

対価がないことだけを理由に §2.3 を撤回できるとの主張を含める。そもそも他人の請求項を支配していないとの反論は妨げない。

## 残る負担・限界

献呈者の反論を狭める。法定方式の不足そのものを補完する効力や、第三者の主張を止める効果は約束しない。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。
