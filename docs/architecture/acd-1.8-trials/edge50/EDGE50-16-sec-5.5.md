# §5.5　実行サービスが生成した複製をキャッシュ経由で渡した場合も保護する

[1.8 試案 §5.5](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L356-L356) · [OSD 8](https://opensource.org/osd) · 採決前の候補。適用版・提出版の記述には使わない。

実行サービスが配布を別のキャッシュに委ねると、利用者の取得するコピーが『サービスが提供したもの』から外れ、§5.5(b) の例外が広がりうる。

## Proposed reading

A service can deliver the executable through a cache. Classify the supply arrangement independently of the network endpoint.

- 現行句　`a copy of the Work that the service provides`
- 候補句　`a copy of the Work supplied as part of that service, directly or through an intermediary`

## 境界をどこに置くか

- サービスの応答が発行した専用 URL から、中継事業者経由で同じ実行ファイルを取得する場合は複製の留保を保つ。
- 利用者が独自に見つけた無関係のミラーは配信委託の証拠にならない。そこからの直接許諾は §2.4 で扱う。

**採否に伴う負担と反対理由**　受け手はサービスとの結び付きを示す必要がある。第三者の運営条件まで一律に取り消せず、既存の速度制限の範囲も変えない。

## 単独で試せる差分

基準 9b8e203b5d の草案に単独で git apply --check と適用を実施。区切り線より下は 5,249 語から 5,256 語（+7）。全 55 項の番号と順序は同じ。 ほかの案と同じ段落を触る場合は候補句単位で統合して再計測する。法的な効果と採決は未確認。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -354,6 +354,7 @@
        (b)  terms or measures the Dedicator applies to that material or to a
             service through which the Dedicator runs the Work for others, other
-            than as to a copy of the Work that the service provides, except a
-            term limiting only the rate of obtaining it.
+            than as to a copy of the Work supplied as part of that service,
+            directly or through an intermediary, except a term limiting only the
+            rate of obtaining it.
 
   5.6  Section 5.5 applies even to Computational Use of that material or
```

作成　OpenAI Codex (ChatGPT) · AI-generated · [ACD-EDGE50-16]
