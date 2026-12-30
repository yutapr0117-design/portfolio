# §2.5　取得品に後付けした無関係な発明まで不行使が広がる読みを抑える

[1.8 試案 §2.5](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L216-L216) · [新規基準 3・7](https://opensource.org/licenses/review-process) · 採決前の候補。適用版・提出版の記述には使わない。

§2.5(b) の末尾で製品を取得した後の行為に、冒頭の侵害行為の限定が掛かるか。特許許諾と違い、取得物を指す語だけでは後の利用まで無限定と読まれうる。

## Proposed reading

Tie the downstream promise to the covered act and claim. Keeping the same physical article does not by itself bring an unrelated retrofit into scope.

- 現行句　`in respect of that thing.`
- 候補句　`in respect of that thing only for acts that would infringe the claim as paragraph (a) or (b) of Section 2.3 states.`

## 境界をどこに置くか

- 対象工程で作った基板を顧客がそのまま使い、同じ対象請求項が問題になる場合の保護を保つ。
- 顧客が独自の電源回路を後付けし、無関係な別の請求項だけを実施する場合、基板の取得を理由に不行使を広げない。

**採否に伴う負担と反対理由**　同じ製品の販売後の行為が §2.3 の動詞に乗らない場合、取得者は従来の広い読みに頼れなくなる。取得物独自の保護が目的なら原文を残す。権利消尽は §6.1 で別に扱う。

## 単独で試せる差分

基準 9b8e203b5d の草案に単独で git apply --check と適用を実施。区切り線より下は 5,249 語から 5,266 語（+17）。全 55 項の番号と順序は同じ。 ほかの案と同じ段落を触る場合は候補句単位で統合して再計測する。法的な効果と採決は未確認。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -214,10 +214,11 @@
             Section 2.3 states, in respect of any such act, or against anyone
             who obtains, directly or indirectly, anything made by an act that
-            Section 2.3 describes, in respect of that thing. Paragraph (b) does
-            not prevent the Dedicator from assisting the owner of a claim of a
-            patent that the Dedicator is entitled to enforce but does not own,
-            to assert or exercise it, as required by a contract the Dedicator
-            made before applying this Dedication, as that contract stood when
-            the Dedicator applied this Dedication;
+            Section 2.3 describes, in respect of that thing only for acts that
+            would infringe the claim as paragraph (a) or (b) of Section 2.3
+            states. Paragraph (b) does not prevent the Dedicator from assisting
+            the owner of a claim of a patent that the Dedicator is entitled to
+            enforce but does not own, to assert or exercise it, as required by a
+            contract the Dedicator made before applying this Dedication, as that
+            contract stood when the Dedicator applied this Dedication;
 
        (c)  any Moral Rights in the Work; or
```

作成　OpenAI Codex (ChatGPT) · AI-generated · [ACD-EDGE50-04]
