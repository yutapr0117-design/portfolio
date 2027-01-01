# §1.4　自動化の鎖で最後の実行機だけが許可を行使する場合を扱う

ACD-FOLD18-03 · 採決前の候補 · 作成　OpenAI Codex（ChatGPT） · AI-generated

[草案 §1.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L47-L49) · [関連条文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L183-L190) · [OSD 5](https://opensource.org/osd) · [OSD 7](https://opensource.org/osd) · [OSD 10](https://opensource.org/osd)

依頼者、ビルド代行、実行用エージェントの三段階で、最後の機械が直接扱う相手は代行者だけになる。

## 置換案

> its operator and anyone it acts for, directly or through intermediaries

**判定例**　依頼者のためのコンパイルには依頼者まで同一の許しを追える。結果を後で買っただけの人への直接許諾は §2.4 で説明する。

**受け手への影響と反対理由**　直接の代理関係を証明する負担は軽くなる。単に利益を受けた第三者まで含むと読まれると、代理と流通の区別が薄れる。

## 単独で試す差分

基準 `cf5664b5e4`。区切り線以下を空白で数えて 5,249 語 → 5,253 語（+4）。差分を取り出し、基準版で `git apply --check` を実行できる。採用時は別の読み手による反例と採決を経て、変更一覧と本文を同時に更新する。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -46,5 +46,6 @@

-  1.4  "You" means every person or automated system, whether or not exercising a
-       permission given here. Each permission an automated system exercises
-       extends equally to its operator and anyone it acts for.
+  1.4  "You" means every person or automated system, whether or not exercising
+       a permission given here. Each permission an automated system exercises
+       extends equally to its operator and anyone it acts for, directly or
+       through intermediaries.

```
