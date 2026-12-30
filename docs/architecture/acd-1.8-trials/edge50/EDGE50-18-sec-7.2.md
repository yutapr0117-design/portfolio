# §7.2　一括担保の中で回収権限が異なる権利の拘束範囲を分ける

[1.8 試案 §7.2](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L419-L420) · [新規基準 2・3](https://opensource.org/licenses/review-process) · 採決前の候補。適用版・提出版の記述には使わない。

同一契約で複数の権利を取得した者が、一件の取立権を理由に他の権利まで同じ立場で拘束されるか。§7.2(a) の譲受人との重なりもある。

## Proposed reading

Assess the entitlement asset by asset. A security package can contain distinct rights with different enforcement mandates.

- 現行句　`if that licensee or secured party is or becomes entitled to enforce it or recover for its infringement against others`
- 候補句　`if and to the extent that the licensee or secured party is or becomes entitled to enforce the particular right, claim, or application or recover for its infringement against others`

## 境界をどこに置くか

- 一括担保のうち A の侵害に限り回収できる者は、まず A についてこの条件を満たす。
- 回収も行使もできない B は、同じ契約に載るだけでは (b) のこの条件を満たさない。(a) の独立適用は残す。

**採否に伴う負担と反対理由**　受け手は対象外となる部分について広い拘束を失いうる。担保権そのものの侵害と読まれないよう、対象が基礎権利であることを文面で保つ必要がある。

## 単独で試せる差分

基準 9b8e203b5d の草案に単独で git apply --check と適用を実施。区切り線より下は 5,249 語から 5,259 語（+10）。全 55 項の番号と順序は同じ。 ほかの案と同じ段落を触る場合は候補句単位で統合して再計測する。法的な効果と採決は未確認。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -417,6 +417,7 @@
             describes is, after this Dedication is applied, transferred, or
             exclusively licensed, or in whose favour a security interest in it
-            is granted if that licensee or secured party is or becomes entitled
-            to enforce it or recover for its infringement against others;
+            is granted if and to the extent that the licensee or secured party
+            is or becomes entitled to enforce the particular right, claim, or
+            application or recover for its infringement against others;
 
        (c)  for Sections 2.5(c) and 2.6, anyone entitled, however that
```

作成　OpenAI Codex (ChatGPT) · AI-generated · [ACD-EDGE50-18]
