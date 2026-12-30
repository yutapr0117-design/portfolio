# §5.4　計算結果の再販許可料をサービス料の例外から外す

[1.8 試案 §5.4](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L342-L343) · [OSD 1](https://opensource.org/osd) · 採決前の候補。適用版・提出版の記述には使わない。

§5.4(c) の支払例外は Work の利用対価だけを明示する。モデル頒布の対象特許の許諾料をサービス費と合意したとき、§2.4 の無償性と衝突する。

## Proposed reading

Price the compute independently of a royalty-free patent permission. The exception can still cover the actual service.

- 現行句　`in either case not for permission to use the Work`
- 候補句　`in either case not for permission this Dedication gives to use any Covered Material`

## 境界をどこに置くか

- 対象特許を使う自社作成モデルの再販許可だけに請求する金額は、明細名がサービスでも例外に置かない。
- 同じモデルを計算するために実際に借りた演算時間の請求は例外に残す。提供者独自の素材は §5.5 を別に見る。

**採否に伴う負担と反対理由**　受け手が自前で持つ権利と ACD の許諾とを混ぜた契約では対価の切り分けが必要。許諾のない成果物まで無料にする読みを防ぐため this Dedication gives を残す。

## 単独で試せる差分

基準 9b8e203b5d の草案に単独で git apply --check と適用を実施。区切り線より下は 5,249 語から 5,253 語（+4）。全 55 項の番号と順序は同じ。 ほかの案と同じ段落を触る場合は候補句単位で統合して再計測する。法的な効果と採決は未確認。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -341,5 +341,5 @@
        (c)  a payment You agreed to make for a copy that the Dedicator provides
             or for a service of the Dedicator, in either case not for permission
-            to use the Work; or
+            this Dedication gives to use any Covered Material; or
 
        (d)  a term, asked of the person submitting a Contribution, about that
```

作成　OpenAI Codex (ChatGPT) · AI-generated · [ACD-EDGE50-15]
