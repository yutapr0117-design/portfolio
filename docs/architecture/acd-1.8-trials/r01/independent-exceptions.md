# ACD 1.8 試案　§6.1 法律の条文に明記されない例外まで排除したように読める限定を外す

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L374-L380) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L184-L188) · [新規基準3](https://opensource.org/licenses/review-process)

## 争点

statutory を反復すると、成文法以外に由来する利用の自由は維持しないという反対解釈を誘います。§6.1 はもともと許諾の外の根拠も扱う箇所です。

## 英文案（本文 +3 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -373,10 +373,11 @@

   6.1  This Dedication gives no patent licence by implication beyond what its
-       words give, and leaves exhaustion, statutory exceptions and statutory
-       limitations on rights intact. It nevertheless excludes no licence that
-       the law implies from the Dedicator's own supply of the Work or of
-       anything else. Except as Sections 2.3, 2.5(d), and 7.2 state, this
-       Dedication affects no right held by anyone other than the Dedicator. It
-       makes no representation that the Work is free of such rights.
+       words give, and leaves exhaustion and all exceptions and limitations
+       on rights under applicable law intact. It nevertheless excludes no
+       licence that the law implies from the Dedicator's own supply of the
+       Work or of anything else. Except as Sections 2.3, 2.5(d), and 7.2
+       state, this Dedication affects no right held by anyone other than the
+       Dedicator. It makes no representation that the Work is free of such
+       rights.

   6.2  This Dedication grants no right in a trademark, trade name, logo, or
```

## 採否を分ける例

ある法域で独立に認められる例外を仮定し、成文法によるものとそれ以外の双方を妨げない。単なる希望から例外を作らず、追加の特許許諾も導かない。

## 残る負担・限界

適用法の確認は受け手に残る。特定の法域でどの例外が成立するかはこの案からは判断できない。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。
