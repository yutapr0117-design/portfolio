# §1.4　自動処理の実行前から委託者と運用者を許諾に含める

[1.8 草案 §1.4・L47–49](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L47-L49) · ACD-CUT18-03 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[OSD 5・人・集団](https://opensource.org/osd) / [OSD 10・技術中立性](https://opensource.org/osd)

## 読みが分かれる点

自動システムが現に行使した許諾だけが人に及ぶという第二文の読みは、未稼働のビルド環境を準備する者にとって不明確。

## 提案

最初から全員を You に入れる定義に一本化する。人が画面を操作したかを権利の起点にしない。

## 境界事例

A firm hires a build farm and cancels its first job. Both humans and entities remain within You even though no agent exercised a permission.

## 採否と受け手への影響

機械の行為を本人に法的に帰属させる保証はない。機械自体を除く変更も行わない。

## 試作用差分

本文 5,249 → 5,245 語（-4）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -46,5 +46,5 @@

-  1.4  "You" means every person or automated system, whether or not exercising a
-       permission given here. Each permission an automated system exercises
-       extends equally to its operator and anyone it acts for.
+  1.4  "You" means every person and automated system, including each operator
+       and anyone a system acts for, whether or not the system or person
+       exercises any permission here.

```
