# §6.3　一文の中の誤りが推薦関係そのものにあるかを区別する

[1.8 試案 §6.3](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L387-L389) · [新規基準 3](https://opensource.org/licenses/review-process) · 採決前の候補。適用版・提出版の記述には使わない。

文全体に誤りがあるだけで『献呈者の推薦』の部分まで虚偽扱いされるか。虚偽でなければならない対象を帰属関係に結び付ける。

## Proposed reading

Locate the falsehood in the asserted relationship. A genuine endorsement and an unrelated factual mistake can coexist in one sentence.

- 現行句　`a false representation that the Dedicator authored, endorsed, approved, sponsored or is associated with a work.`
- 候補句　`a representation falsely attributing authorship, endorsement, approval, sponsorship or association with a work to the Dedicator.`

## 境界をどこに置くか

- 『献呈者がこの派生版を承認した』という架空の表示には §6.3 の例外を残す。
- 推薦は事実だが同じ文に発売月の誤記があるだけなら、推薦の虚偽を理由に保護を外さない。

**採否に伴う負担と反対理由**　誤った時点の記述が推薦対象の版まで変える場合は、なお帰属が虚偽になりうる。受け手には表示全体の正確さの保証は与えない。

## 単独で試せる差分

基準 9b8e203b5d の草案に単独で git apply --check と適用を実施。区切り線より下は 5,249 語から 5,249 語（0）。全 55 項の番号と順序は同じ。 ほかの案と同じ段落を触る場合は候補句単位で統合して再計測する。法的な効果と採決は未確認。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -385,9 +385,9 @@
        who made it.
 
-  6.3  Sections 2.5(c), 2.5(d), and 2.6 do not reach a false representation that
-       the Dedicator authored, endorsed, approved, sponsored or is associated
-       with a work. Omitting attribution alone, or retaining a notice that
-       accompanied or was contained in the Work, is no false statement or
-       representation here.
+  6.3  Sections 2.5(c), 2.5(d), and 2.6 do not reach a representation falsely
+       attributing authorship, endorsement, approval, sponsorship or association
+       with a work to the Dedicator. Omitting attribution alone, or retaining a
+       notice that accompanied or was contained in the Work, is no false
+       statement or representation here.
 
   6.4  This Dedication grants no permission under data protection law or under a
```

作成　OpenAI Codex (ChatGPT) · AI-generated · [ACD-EDGE50-26]
