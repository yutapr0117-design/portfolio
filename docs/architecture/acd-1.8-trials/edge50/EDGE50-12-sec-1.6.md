# §1.6　保護が復活した権利と過去に消滅した権利の連続性を定める

[1.8 試案 §1.6](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L64-L65) · [新規基準 3](https://opensource.org/licenses/review-process) · 採決前の候補。適用版・提出版の記述には使わない。

§2.4 は許諾期間の復活を明記するが、§2.5(a) で参照する定義自体が途切れると、不行使の約束が別の扱いになる。

## Proposed reading

Restoring the same right should preserve the object of the covenant as well as the duration of a licence. A fresh right in a new edition is a different question.

- 現行句　`remains one after the Dedicator ceases to hold it.`
- 候補句　`remains one after the Dedicator ceases to hold it, including on restoration or revival of that same right.`

## 境界をどこに置くか

- 公表後にいったん消滅した同じ権利が復活する場合、元の献呈者の不行使を改めて検討できる。
- 第三者の新しい編集著作物に独立して生じた権利は、先の権利の復活として扱わない。

**採否に伴う負担と反対理由**　受け手には同一性の説明が必要で、第三者を新たに拘束しない。§2.1 と §2.4 の既存の期間表現だけで十分なら追加しない。

## 単独で試せる差分

基準 9b8e203b5d の草案に単独で git apply --check と適用を実施。区切り線より下は 5,249 語から 5,258 語（+9）。全 55 項の番号と順序は同じ。 ほかの案と同じ段落を触る場合は候補句単位で統合して再計測する。法的な効果と採決は未確認。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -63,5 +63,6 @@
        personality rights. A right that is a Covered Right when the Dedicator
        applies this Dedication or at any later time remains one after the
-       Dedicator ceases to hold it.
+       Dedicator ceases to hold it, including on restoration or revival of that
+       same right.
 
   1.7  "Patent Claims" means claims of patents that the Dedicator owns, solely
```

作成　OpenAI Codex (ChatGPT) · AI-generated · [ACD-EDGE50-12]
