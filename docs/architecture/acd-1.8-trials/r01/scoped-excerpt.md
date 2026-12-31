# ACD 1.8 試案　§1.2 一部を指定した献呈がファイル全体へ広がる読みを防ぐ

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L36-L38) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L140-L141) · [OSD 8](https://opensource.org/osd)

## 争点

§10.2 のマーカーがファイルの一部を囲むとき、§1.2 の part の母体をファイルと取ると外側の関数まで無条件で取り出せるように見えます。

## 英文案（本文 +3 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -35,6 +35,6 @@

   1.2  "Work" means the material the Dedicator applied this Dedication to, in
-       any form and medium, including each separable part but excluding this
-       Dedication's text.
+       any form and medium, including each separable part of that material
+       but excluding this Dedication's text.

   1.3  "Dedicator" means each person who applies this Dedication, personally or
```

## 採否を分ける例

関数 A と B が一つのファイルにあり、A だけを囲む。A 内の独立した表を抜き出しても許諾は残り、B を別ファイルに移しても新たに許諾されない。

## 残る負担・限界

境界を指定する側が何を指したかは依然 §10.2 による。分離可能性そのものは定義しないため、密結合した関数の扱いは残る。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。
