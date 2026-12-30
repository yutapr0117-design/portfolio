# §1.3　複数の献呈者の独立性を法律用語 severally に頼らず示す

[1.8 試案 §1.3](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L41-L44) · [新規基準 4](https://opensource.org/licenses/review-process) · 採決前の候補。適用版・提出版の記述には使わない。

共同制作物を見た読者が、全員の署名が揃わないと誰の献呈も成立しないと誤読しうる。定義・独立性・失敗時の効果の三文を二文で表す。

## Proposed reading

Use the effects of separate action to explain the rule. Check that the reader can still map each person to that person's material.

- 現行句　`For each Dedicator the Work is the material to which that person has applied it. This Dedication operates severally. Failure of one Dedicator's act does not affect another's.`
- 候補句　`Each Dedicator acts separately as to the material that person dedicates. Failure of one act does not affect another Dedicator's act.`

## 境界をどこに置くか

- 甲の素材と乙の素材を一緒に配るとき、甲の授権に不備があっても乙の有効な行為は残る。
- 甲が提出していない乙の素材を甲の Work とする根拠にはならない。共有物の処分権限は別に確認する。

**採否に伴う負担と反対理由**　Work の明示的な再定義が消えるため、同じ作品の別の部分を二人が献呈する例を §1.2 と合わせて読めなければ原文を残す。

## 単独で試せる差分

基準 9b8e203b5d の草案に単独で git apply --check と適用を実施。区切り線より下は 5,249 語から 5,242 語（-7）。全 55 項の番号と順序は同じ。 ほかの案と同じ段落を触る場合は候補句単位で統合して再計測する。法的な効果と採決は未確認。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -39,9 +39,8 @@
 
   1.3  "Dedicator" means each person who applies this Dedication, personally or
-       through another with that person's authority. For each Dedicator the Work
-       is the material to which that person has applied it. This Dedication
-       operates severally. Failure of one Dedicator's act does not affect
-       another's. Neither succession to a Dedicator nor inclusion in Section 7.2
-       makes a person a Dedicator.
+       through another with that person's authority. Each Dedicator acts
+       separately as to the material that person dedicates. Failure of one act
+       does not affect another Dedicator's act. Neither succession to a
+       Dedicator nor inclusion in Section 7.2 makes a person a Dedicator.
 
   1.4  "You" means every person or automated system, whether or not exercising a
```

作成　OpenAI Codex (ChatGPT) · AI-generated · [ACD-EDGE50-22]
