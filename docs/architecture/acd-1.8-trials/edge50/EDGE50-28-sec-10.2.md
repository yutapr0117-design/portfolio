# §10.2　範囲指定が部分的に重なったときの通知の優先範囲を区切る

[1.8 試案 §10.2](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L548-L549) · [新規基準 5・8](https://opensource.org/licenses/review-process) · 採決前の候補。適用版・提出版の記述には使わない。

二つの範囲指定が一部だけ交差する場合、行数の少ないほうを narrower とみなすか、完全な包含を要するか。行数の比較だけでは移植で結論が変わる。

## Proposed reading

Define narrowness by containment rather than length. A short span that crosses the boundary is not automatically an exception.

- 現行句　`This holds only for a narrower notice that the Dedicator concerned placed`
- 候補句　`A notice is narrower only if it covers a strict subset of what this Dedication would otherwise cover under that notice of application or under Section 10.4. This exception requires a narrower notice that the Dedicator concerned placed`

## 境界をどこに置くか

- 全体の適用通知の内側で関数一つを別条件のみとした場合、部分集合として例外を検討する。
- 1〜80 行と 70〜100 行の指定が交差する場合、31 行のほうが短いだけでは 70〜80 行の優先を与えない。

**採否に伴う負担と反対理由**　交差する領域では献呈者の意図より広い許諾を受け手が信頼する危険が残る。寄与一件の全体を外す §10.4 の別個の声明が制約されないかも確かめたい。

## 単独で試せる差分

基準 9b8e203b5d の草案に単独で git apply --check と適用を実施。区切り線より下は 5,249 語から 5,275 語（+26）。全 55 項の番号と順序は同じ。 ほかの案と同じ段落を触る場合は候補句単位で統合して再計測する。法的な効果と採決は未確認。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -546,15 +546,17 @@
        instead of this Dedication or, other than by a request, preference or
        expectation, states, identifying this Dedication, is wholly outside this
-       Dedication. This holds only for a narrower notice that the Dedicator
-       concerned placed with the material no later than the time Section 10.2
-       states, or, for a Contribution, the time it is submitted. Except as to a
-       statement that Section 10.4 describes, a notice that adds terms to this
-       Dedication, or expresses anything Section 4.4 describes, puts nothing
-       under other terms. A notice that is only a Reservation puts nothing under
-       other terms, and a copyright notice, or a statement that rights are
-       reserved, that the Dedicator placed and that names no other licence or
-       terms puts nothing under other terms. In Section 10.2, a notice placed
-       with a Dedicator's authority is placed by that Dedicator. Section 10.1
-       identifiers match regardless of case.
+       Dedication. A notice is narrower only if it covers a strict subset of
+       what this Dedication would otherwise cover under that notice of
+       application or under Section 10.4. This exception requires a narrower
+       notice that the Dedicator concerned placed with the material no later
+       than the time Section 10.2 states, or, for a Contribution, the time it is
+       submitted. Except as to a statement that Section 10.4 describes, a notice
+       that adds terms to this Dedication, or expresses anything Section 4.4
+       describes, puts nothing under other terms. A notice that is only a
+       Reservation puts nothing under other terms, and a copyright notice, or a
+       statement that rights are reserved, that the Dedicator placed and that
+       names no other licence or terms puts nothing under other terms. In
+       Section 10.2, a notice placed with a Dedicator's authority is placed by
+       that Dedicator. Section 10.1 identifiers match regardless of case.
 
   10.3 Anyone holding or potentially holding rights of their own in material may
```

作成　OpenAI Codex (ChatGPT) · AI-generated · [ACD-EDGE50-28]
