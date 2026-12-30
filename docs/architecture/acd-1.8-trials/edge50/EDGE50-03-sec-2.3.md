# §2.3　外部論文への参照だけで論文中の機能まで教えたことにしない

[1.8 試案 §2.3](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L174-L174) · [新規基準 3・7](https://opensource.org/licenses/review-process) · 採決前の候補。適用版・提出版の記述には使わない。

配布した処理系の参考文献欄から、別論文だけが説明する技術まで特許許諾が伸びると読める。逆に文献の引用があるだけで、本体が実装する機能まで除かれると狭すぎる。

## Proposed reading

A bibliography is weak evidence of what a program teaches. Test the particular feature against the program, including any instructions actually supplied.

- 現行句　`or was the starting point for what was made.`
- 候補句　`or was the starting point for what was made. A citation alone does not teach a feature described only in the work cited.`

## 境界をどこに置くか

- 文献名と URL しかなく、論文の機能 F をコードも説明も含まない場合、参照一つで全機能を含めない。
- 同じ URL と一緒に F の擬似コードが置かれた場合、本文が教えた F を独立に判定する。

**採否に伴う負担と反対理由**　参照による技術の取り込みを期待した受け手は立証を要する。単なるリンクと明示の取り込みの境界は残る。個別機能を一律に除く文案は避ける。

## 単独で試せる差分

基準 9b8e203b5d の草案に単独で git apply --check と適用を実施。区切り線より下は 5,249 語から 5,263 語（+14）。全 55 項の番号と順序は同じ。 ほかの案と同じ段落を触る場合は候補句単位で統合して再計測する。法的な効果と採決は未確認。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -173,4 +173,6 @@
             A feature is not learned or extracted from the Work merely because
             the Work was processed, or was the starting point for what was made.
+            A citation alone does not teach a feature described only in the work
+            cited.
 
        Where the Dedicator applies this Dedication to a Contribution only as
```

作成　OpenAI Codex (ChatGPT) · AI-generated · [ACD-EDGE50-03]
