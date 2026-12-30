# §5.3　方式不足を主張しない約束と第三者に対する効力を混同させない

[1.8 試案 §5.3](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L324-L326) · [新規基準 2・4](https://opensource.org/licenses/review-process) · 採決前の候補。適用版・提出版の記述には使わない。

挿入句のため、方式不備があるなら献呈者が取消しを選べると読み飛ばしやすい。主張を封じる主体と根拠を隣に置く。

## Proposed reading

Put the actor next to the objection. Preserve the independent covenant even where the local law of estoppel gives no relief.

- 現行句　`The Dedicator covenants not to assert that, for want of consideration or formality, this Dedication is revocable or ineffective. To the fullest extent the law permits, the Dedicator is estopped from doing so.`
- 候補句　`The Dedicator covenants not to invoke missing consideration or formalities to claim that this Dedication is revocable or ineffective and, so far as law permits, is estopped from doing so.`

## 境界をどこに置くか

- 対価を受け取らなかった献呈者がそれだけを理由に効力を否定することを禁じる。
- 無関係の権利者が自分の権利を主張する行為や裁判所の職権判断まで封じない。

**採否に伴う負担と反対理由**　二つの約束を一文にまとめると法律上の限界が前半の誓約にも掛かる印象が残る。受け手が別々に援用できるかを独立の読み手にも確認したい。

## 単独で試せる差分

基準 9b8e203b5d の草案に単独で git apply --check と適用を実施。区切り線より下は 5,249 語から 5,246 語（-3）。全 55 項の番号と順序は同じ。 ほかの案と同じ段落を触る場合は候補句単位で統合して再計測する。法的な効果と採決は未確認。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -322,7 +322,7 @@
        information to forbid either.
 
-  5.3  The Dedicator covenants not to assert that, for want of consideration or
-       formality, this Dedication is revocable or ineffective. To the fullest
-       extent the law permits, the Dedicator is estopped from doing so.
+  5.3  The Dedicator covenants not to invoke missing consideration or
+       formalities to claim that this Dedication is revocable or ineffective
+       and, so far as law permits, is estopped from doing so.
 
   5.4  Sections 2.5(d) and 5.1 do not reach:
```

作成　OpenAI Codex (ChatGPT) · AI-generated · [ACD-EDGE50-25]
