# §1.11　提出画面で示した特許許諾がどの版か判別できることを求める

[1.8 試案 §1.11](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L103-L105) · [新規基準 5・6](https://opensource.org/licenses/review-process) · 採決前の候補。適用版・提出版の記述には使わない。

リポジトリが移行中で、配布版と投稿フォームの指す版が違う。提出者が見た特許条件を、後日切り替えた既定版から推測する危険がある。

## Proposed reading

Assess the version disclosed to the submitter at the time of submission. A later change of the repository default cannot supply missing patent notice.

- 現行句　`that states that material submitted for inclusion is dedicated under this Dedication and that this includes its patent licence.`
- 候補句　`that identifies this version and states that submissions for inclusion are dedicated under it, including its patent licence.`

## 境界をどこに置くか

- フォームがこの版を名指しして特許許諾を明示した場合は、別の安定版も配布中であることだけでは除外しない。
- 旧版を掲げたフォームで提出し、その後管理者が既定版を替えても、新版への寄与を遡って認めない。

**採否に伴う負担と反対理由**　版の表示を欠く従来フォームからの寄与を受け手が失うおそれがあり、組入れ時に §10.4 の識別負担が増える。通常の再配布にはフォームも署名も要求しない。

## 単独で試せる差分

基準 9b8e203b5d の草案に単独で git apply --check と適用を実施。区切り線より下は 5,249 語から 5,248 語（-1）。全 55 項の番号と順序は同じ。 ほかの案と同じ段落を触る場合は候補句単位で統合して再計測する。法的な効果と採決は未確認。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -102,13 +102,13 @@
        those invited to contribute, with a notice, shown, where the material is
        submitted, to the person submitting it before it is submitted, that
-       states that material submitted for inclusion is dedicated under this
-       Dedication and that this includes its patent licence. Material is
-       excluded if it is marked, when sent, in the material or a record
-       published with it, as being for discussion only, or is submitted to a
-       repository or forum that puts such submissions wholly under other terms
-       instead. A Section 5.4(d) term alone does not do so. Material that a
-       person marks, when submitted, in the material or a record published with
-       it, as not being a Contribution is excluded as to that person and anyone
-       with whose authority that person marks it.
+       identifies this version and states that submissions for inclusion are
+       dedicated under it, including its patent licence. Material is excluded if
+       it is marked, when sent, in the material or a record published with it,
+       as being for discussion only, or is submitted to a repository or forum
+       that puts such submissions wholly under other terms instead. A Section
+       5.4(d) term alone does not do so. Material that a person marks, when
+       submitted, in the material or a record published with it, as not being a
+       Contribution is excluded as to that person and anyone with whose
+       authority that person marks it.
 
   1.12 The singular includes the plural and the reverse; "person" includes an
```

作成　OpenAI Codex (ChatGPT) · AI-generated · [ACD-EDGE50-07]
