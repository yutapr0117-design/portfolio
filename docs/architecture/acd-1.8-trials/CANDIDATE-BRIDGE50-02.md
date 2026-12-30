# §2.5(a)　直接徴収を放棄する対象を同じ段落の不行使対象と揃える

[1.8 試案 §2.5(a) L203–203](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L203-L203) ／ [新規基準 2・3](https://opensource.org/licenses/review-process) ／ 採決前の比較案。適用中の版、提出対象、採決記録は変えない。

冒頭は Work と Result を挙げるが、団体への委託が続く場合の nevertheless 以下は Work しか挙げない。モデルの利用に別個の直接請求がある、との反論をどう扱うか。

## 原文と置換候補

> collect royalties directly from You for the use of the Work.

↓

> collect royalties directly from You for the use of the Work or, under a Covered Right, of any Result.

## 境界を分ける事例

- 原作を含まない推論結果の再利用について、献呈者自身が原作の Covered Right に基づく使用料を求める場合を拾う。
- 団体が自分の名で持つ権利や、献呈者が別に販売する計算サービスの代金まで消さない。§5.4(c) と §5.6 を併読する。

## 採用の代償と原文を残す理由

利用者に新しい負担はないが、献呈者が残したつもりの直接請求を失い得る。§1.9 がすでに Result の利用を含むという反論を踏まえ、明記の価値を判断する。

## 本文への差分

基準 9b8e203b5d。区切り線より下の空白区切りで 5249 → 5257 語（+8）。単独適用で計測。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -200,7 +200,8 @@
             while that assignment or entrustment continues on the terms then
             agreed or as later changed without the Dedicator's agreement. The
             Dedicator nevertheless waives, so far as it can, any right to
-            collect royalties directly from You for the use of the Work. The
+            collect royalties directly from You for the use of the Work or,
+            under a Covered Right, of any Result. The
             Dedicator will identify, in a form that accompanies the Work, the
             organisation, the material, and the rights it so assigned or
             entrusted, when it applies this Dedication to, or includes in the
```

OpenAI Codex (ChatGPT) · AI-generated
