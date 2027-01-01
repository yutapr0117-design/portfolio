# §1.2　配布単位が変わってもソフトウェアの対象範囲を保つ

[1.8 草案 §1.2・L36–38](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L36-L38) · ACD-CUT18-01 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[OSD 8・特定製品からの独立](https://opensource.org/osd) / [OSD 2・ソースコード](https://opensource.org/osd) / [新規基準 1・再利用性](https://opensource.org/licenses/review-process)

## 読みが分かれる点

配布物全体に付いた通知と、構成ライブラリだけの通知とで、分離後のソースが Work に入る根拠が見えにくい。

## 提案

ソフトウェアを明示し、対象を決める行為と、そこから切り出した部分を追う規則を分ける。§10.2 の狭い通知を先に適用する。

## 境界事例

An archive identifies only library L. Its header remains covered when extracted. A build tool shipped beside L does not enter through the word 'software'.

## 採否と受け手への影響

素材がソフトウェアに限られるとの反対読みには including が必要。§2.2 はソースの入手可能性を保証しない。#21896 の二語追加案と択一で比較する。

## 試作用差分

本文 5,249 → 5,253 語（+4）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -35,5 +35,5 @@

-  1.2  "Work" means the material the Dedicator applied this Dedication to, in
-       any form and medium, including each separable part but excluding this
-       Dedication's text.
+  1.2  "Work" means the material, including software, to which the Dedicator
+       applies this Dedication. It covers all forms and media, including each
+       separable part, but excludes this Dedication's text.

```
