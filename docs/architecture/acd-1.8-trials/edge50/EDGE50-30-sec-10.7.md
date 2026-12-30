# §10.7　許諾文の作者が後の版の公表で旧版の利用許可を引き揚げられないと示す

[1.8 試案 §10.7](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L619-L619) · [新規基準 1・2](https://opensource.org/licenses/review-process) · 採決前の候補。適用版・提出版の記述には使わない。

§10.5(c) の新版発行権と §10.3 の誰でも適用できる権限が別々にある。管理者交代後に旧版を新規採用できるかを導入者が誤りやすい。

## Proposed reading

Preserve adoption of an earlier text by a new project. That permission does not carry the Steward's power to publish a successor.

- 現行句　`which the authors of this text give irrevocably.`
- 候補句　`which the authors of this text give irrevocably, even after publication of another version or a change of Steward.`

## 境界をどこに置くか

- 新管理者が次版を公表した翌日に、第三者が旧版のまま自作に初めて適用する権限を保つ。
- 旧版と同じ識別子で第三者が改訂版を発行する権限は得ない。新管理者の地位も取得しない。

**採否に伴う負担と反対理由**　irrevocably で既に足り、列挙以外の出来事には取消可能との反対解釈が気になる。旧版の保守や配布の継続まで約束しない。

## 単独で試せる差分

基準 9b8e203b5d の草案に単独で git apply --check と適用を実施。区切り線より下は 5,249 語から 5,260 語（+11）。全 55 項の番号と順序は同じ。 ほかの案と同じ段落を触る場合は候補句単位で統合して再計測する。法的な効果と採決は未確認。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -617,5 +617,6 @@
        terms of the Work and impose nothing upon You in respect of the Work.
        Section 6.1 does not limit the permissions in Sections 10.3 and 10.5,
-       which the authors of this text give irrevocably.
+       which the authors of this text give irrevocably, even after publication
+       of another version or a change of Steward.
 
 END OF TERMS
```

作成　OpenAI Codex (ChatGPT) · AI-generated · [ACD-EDGE50-30]
