# §2.5　他人が保有する請求について支配を測る時点を行為時に置く

[1.8 試案 §2.5](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L229-L231) · [新規基準 3](https://opensource.org/licenses/review-process) · 採決前の候補。適用版・提出版の記述には使わない。

§2.5(d) の支配を作品の利用時に固定すると、後から請求を取得して行使する場合が抜けうる。§1.7 の time in question を具体化したい。

## Proposed reading

Test each act of enforcement or assistance when it happens. Do not infer that a claim acquired after the original use is outside the promise.

- 現行句　`a claim that the Dedicator holds or controls, or that another person holds through the Dedicator.`
- 候補句　`a claim that, at the time of the assertion, exercise, authorisation or assistance, the Dedicator holds or controls or another person holds through the Dedicator.`

## 境界をどこに置くか

- 利用時は無関係だった献呈者が後日その請求を取得し、許された使用だけを理由に訴えるなら行使時を調べる。
- 独立した第三者が自分の請求を自分で行使するだけなら、献呈者を通じた保有でもない限り対象外。

**採否に伴う負担と反対理由**　利用時に支配し、行使を援助する直前に手放した場合は保護が狭まりうる。§7.5 の対象と移転経路を照合できないなら過去の支配も残す案を再検討する。

## 単独で試せる差分

基準 9b8e203b5d の草案に単独で git apply --check と適用を実施。区切り線より下は 5,249 語から 5,258 語（+9）。全 55 項の番号と順序は同じ。 ほかの案と同じ段落を触る場合は候補句単位で統合して再計測する。法的な効果と採決は未確認。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -228,6 +228,7 @@
             use or of what the Work contains, including claims under a right of
             privacy, publicity, or personality. Paragraph (d) reaches only a
-            claim that the Dedicator holds or controls, or that another person
-            holds through the Dedicator.
+            claim that, at the time of the assertion, exercise, authorisation or
+            assistance, the Dedicator holds or controls or another person holds
+            through the Dedicator.
 
   2.6  Moral Rights. The Dedicator waives all the Dedicator's Moral Rights in
```

作成　OpenAI Codex (ChatGPT) · AI-generated · [ACD-EDGE50-13]
