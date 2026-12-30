# §2.7　独立性を他の許諾の有効性の調査義務から切り離して短くする

[1.8 試案 §2.7](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L246-L248) · [新規基準 4・8](https://opensource.org/licenses/review-process) · 採決前の候補。適用版・提出版の記述には使わない。

別の法律行為が効かない場合と受け手が効力を知らない場合とが三文に散り、どちらに None が掛かるか戻って読む必要がある。

## Proposed reading

Preserve both independence and the absence of a preliminary investigation. A known failure and an unresolved question should lead to the same next step.

- 現行句　`whether or not another is effective. You need not determine which of them is effective anywhere. None depends on the answer.`
- 候補句　`regardless of any other's effectiveness. You need not determine which are effective in any jurisdiction.`

## 境界をどこに置くか

- ある地域で放棄が効かないと判明しても、同地の許諾は固有の要件で判断する。
- 効力が未確定でも、受け手がその判定を先に済ませることを ACD は要求しない。

**採否に伴う負担と反対理由**　判断結果に依存しないという念押しが消える。受け手の誤判定による保護喪失を第一文だけで否定できないなら短縮しない。

## 単独で試せる差分

基準 9b8e203b5d の草案に単独で git apply --check と適用を実施。区切り線より下は 5,249 語から 5,243 語（-6）。全 55 項の番号と順序は同じ。 ほかの案と同じ段落を触る場合は候補句単位で統合して再計測する。法的な効果と採決は未確認。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -244,7 +244,7 @@
        authorisation, withdrawal, disclaimer, limitation, and covenant in this
        Dedication is given in its own right, cumulatively, for every
-       jurisdiction, and to the fullest extent the law permits, whether or not
-       another is effective. You need not determine which of them is effective
-       anywhere. None depends on the answer.
+       jurisdiction, and to the fullest extent the law permits, regardless of
+       any other's effectiveness. You need not determine which are effective in
+       any jurisdiction.
 
 3. MACHINE LEARNING RESERVATIONS AND MACHINE-GENERATED MATERIAL
```

作成　OpenAI Codex (ChatGPT) · AI-generated · [ACD-EDGE50-23]
