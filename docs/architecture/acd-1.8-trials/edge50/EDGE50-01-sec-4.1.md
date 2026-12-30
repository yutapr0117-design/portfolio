# §4.1　免責の適用を利用許諾の停止条件と読める接続を解く

[1.8 試案 §4.1](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L273-L273) · [OSD 7](https://opensource.org/osd) · 採決前の候補。適用版・提出版の記述には使わない。

配布先が免責に同意する書面を拒むと、§4.1 の例外に §8 全体が置かれているため、免責を受け入れなければ複製できないと読まれる余地がある。§4.2 の承諾規定との切り分けが必要になる。

## Proposed reading

Apply the warranty and liability rules to the remedy. A distributor cannot turn a release of claims into the price of the direct grant.

- 現行句　`or as Section 8 states.`
- 候補句　`or to the extent Section 8 limits warranties or liability. Section 8 does not condition any permission on a release of claims by You.`

## 境界をどこに置くか

- 故障で損害請求を留保した購入者にも複製許諾は届く。免責への署名は求めない。
- 同じ購入者が損害賠償を請求できる額には、なお §8.2 とその例外が働く。

**採否に伴う負担と反対理由**　§4.1 後段だけで十分なら追記は冗長。受け手に損害賠償の新たな権利は生じず、献呈者は免責を個別の権利放棄書と交換する読みを失う。

## 単独で試せる差分

基準 9b8e203b5d の草案に単独で git apply --check と適用を実施。区切り線より下は 5,249 語から 5,268 語（+19）。全 55 項の番号と順序は同じ。 ほかの案と同じ段落を触る場合は候補句単位で統合して再計測する。法的な効果と採決は未確認。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -271,7 +271,8 @@
        in respect of Covered Material, other than in Your capacity as a
        Dedicator or, even if You are not one, so far as Section 7.2 binds You,
-       or as Section 8 states. No permission given here terminates or narrows,
-       under this Dedication, for any reason, including litigation by You
-       against anyone.
+       or to the extent Section 8 limits warranties or liability. Section 8 does
+       not condition any permission on a release of claims by You. No permission
+       given here terminates or narrows, under this Dedication, for any reason,
+       including litigation by You against anyone.
 
   4.2  In particular, You need not know of or accept this Dedication, give
```

作成　OpenAI Codex (ChatGPT) · AI-generated · [ACD-EDGE50-01]
