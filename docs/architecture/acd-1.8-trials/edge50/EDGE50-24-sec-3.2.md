# §3.2　生成部分に関する権利の存否と後日の認定を一つの時制で読めるようにする

[1.8 試案 §3.2](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L265-L266) · [新規基準 3・4](https://opensource.org/licenses/review-process) · 採決前の候補。適用版・提出版の記述には使わない。

後日初めて存在が確認された権利は、§1.6 の『後から取得する権利』とは成立の経緯が違う。判決を経た認定だけを要求するような held の読みを減らす。

## Proposed reading

Keep later recognition distinct from later acquisition. Recognition is not a new step the recipient must obtain.

- 現行句　`This Dedication covers every right within its scope that subsists or is later held to subsist.`
- 候補句　`This Dedication covers rights within its scope even if recognised only later.`

## 境界をどこに置くか

- 公開時から存在した権利が後で確認されても、発見が遅れたことだけで対象から外さない。
- 後発の第三者が作った別の編集部分は、後で発見されたというだけでは献呈者の権利に変わらない。

**採否に伴う負担と反対理由**　recognised が法改正による新設を含むように見えうる。既得権と後発の権利の時点は §1.6 で確認し、遡及効まで意味するなら採らない。

## 単独で試せる差分

基準 9b8e203b5d の草案に単独で git apply --check と適用を実施。区切り線より下は 5,249 語から 5,245 語（-4）。全 55 項の番号と順序は同じ。 ほかの案と同じ段落を触る場合は候補句単位で統合して再計測する。法的な効果と採決は未確認。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -263,6 +263,6 @@
        direction, review or editing, and asserts none in it. You need not
        determine which parts of the Work are so generated. No permission here
-       depends on the answer. This Dedication covers every right within its
-       scope that subsists or is later held to subsist.
+       depends on the answer. This Dedication covers rights within its scope
+       even if recognised only later.
 
 4. NO CONDITIONS
```

作成　OpenAI Codex (ChatGPT) · AI-generated · [ACD-EDGE50-24]
