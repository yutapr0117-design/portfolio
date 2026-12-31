# ACD 1.8 試案　§5.1 配布済みソフトを遠隔停止して追加条件を課す場合を例示する

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L304-L308) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L280-L293) · [OSD 10](https://opensource.org/osd)

## 争点

契約に同意しなければ既配布のローカル機能を停止する仕組みは、条件の提示と技術的な執行が分かれます。§5.2 の不行使だけで停止措置自体を処理できるとは限りません。

## 英文案（本文 +1 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -303,8 +303,9 @@

   5.1  The Dedicator covenants not to impose, by contract, terms of service,
-       acceptable-use policy, access condition, registration requirement or any
-       other collateral means, in respect of the Work, anything derived from it,
-       or any Result by reason of its being a Result, a condition, obligation,
-       or restriction that this Dedication does not itself impose.
+       acceptable-use policy, access condition, registration requirement,
+       remote disablement or other collateral means, in respect of the Work,
+       anything derived from it, or any Result by reason of its being a
+       Result, a condition, obligation, or restriction that this Dedication
+       does not itself impose.

   5.2  The Dedicator covenants not to assert rights concerning any technological
```

## 採否を分ける例

既配布ソフトの起動を後付けの利用者登録に結びつける措置を扱う。独立した有償クラウドの終了や保守終了だけでは同じ結論を出さない。

## 残る負担・限界

既存コピーの利用を制約する安全上の停止にも争いが生じ得る。恒久的な稼働保証に変わる解釈なら §8.1 との整合を再検討する。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。
