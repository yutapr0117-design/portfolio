# §7.6　受け手が新しい登録事項を求められた場合の再署名を明確にする

[1.8 試案 §7.6](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L449-L450) · [新規基準 6](https://opensource.org/licenses/review-process) · 採決前の候補。適用版・提出版の記述には使わない。

署名した書類が形式不備で差し戻された後、一度協力すれば約束を履行し終えたと読めると、受け手は登録を完成できない。

## Proposed reading

A registry may reject a filing even after signature. Tie any renewed assistance to a documented registry requirement.

- 現行句　`any document that a public register requires to record the requester's licence under Section 2.2 or 2.3.`
- 候補句　`each document a public register requires to record the requester's licence under Section 2.2 or 2.3, including a required correction to a rejected filing.`

## 境界をどこに置くか

- 公簿側が訂正済み書式を要求した場合、依頼者の費用で再署名を求め得る。
- 販売先が独自の証明欄を足しただけなら、公簿の要求ではない。非公開の氏名を公表させる例外も作らない。

**採否に伴う負担と反対理由**　受け手を兼ねる献呈者には繰り返しの事務負担が増える。any document で既に足りる場合には重複を避ける。

## 単独で試せる差分

基準 9b8e203b5d の草案に単独で git apply --check と適用を実施。区切り線より下は 5,249 語から 5,256 語（+7）。全 55 項の番号と順序は同じ。 ほかの案と同じ段落を触る場合は候補句単位で統合して再計測する。法的な効果と採決は未確認。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -447,8 +447,8 @@
 
   7.6  The Dedicator covenants to sign, on request and at the requester's
-       expense, any document that a public register requires to record the
-       requester's licence under Section 2.2 or 2.3. The Dedicator need not
-       thereby disclose publicly any identity the Dedicator has not already
-       disclosed publicly.
+       expense, each document a public register requires to record the
+       requester's licence under Section 2.2 or 2.3, including a required
+       correction to a rejected filing. The Dedicator need not thereby disclose
+       publicly any identity the Dedicator has not already disclosed publicly.
 
 8. NO WARRANTY AND LIMITED LIABILITY
```

作成　OpenAI Codex (ChatGPT) · AI-generated · [ACD-EDGE50-27]
