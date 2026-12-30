# §9.2　条項の一部だけが効かないとき地域内でも残りを温存する

[1.8 試案 §9.2](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L499-L499) · [新規基準 5](https://opensource.org/licenses/review-process) · 採決前の候補。適用版・提出版の記述には使わない。

一つの項に許諾と別の約束が同居するとき、無効な従属句だけでは can stand alone を満たしにくく、項ごと削る可能性がある。

## Proposed reading

Preserve locally valid grants where the defective fragment is not a grammatical sentence. Removing a negation that reverses the remainder is not a neutral severance.

- 現行句　`If it cannot be reformed, it is treated as severed there only.`
- 候補句　`If reformation fails, only the smallest part that can be removed without changing the meaning of the rest is severed there.`

## 境界をどこに置くか

- ある地域で一つの独立した列挙だけが効かず、残りの意味を保てるなら、その部分だけを切り離す。
- 否定語だけを除いて禁止を許可に反転する切り方は選ばない。ほかの地域の文言にも影響を与えない。

**採否に伴う負担と反対理由**　切り取る最小単位を争う余地がある。残せる部分がない場合や既存の冒頭要件が狭すぎる場合は、§2.7 の独立性にも照らして一体で再検討する。

## 単独で試せる差分

基準 9b8e203b5d の草案に単独で git apply --check と適用を実施。区切り線より下は 5,249 語から 5,258 語（+9）。全 55 項の番号と順序は同じ。 ほかの案と同じ段落を触る場合は候補句単位で統合して再計測する。法的な効果と採決は未確認。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -497,6 +497,7 @@
        little as necessary for validity and enforceability while preserving its
        purpose. Reformation narrows Your permissions only as that jurisdiction
-       requires. If it cannot be reformed, it is treated as severed there only.
-       The rest remains fully effective everywhere.
+       requires. If reformation fails, only the smallest part that can be
+       removed without changing the meaning of the rest is severed there. The
+       rest remains fully effective everywhere.
 
   9.3  This Dedication specifies neither governing law nor forum. This English
```

作成　OpenAI Codex (ChatGPT) · AI-generated · [ACD-EDGE50-20]
