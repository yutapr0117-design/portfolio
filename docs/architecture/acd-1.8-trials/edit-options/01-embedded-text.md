# §1.2　ソースに埋め込んだ許諾文の除外をファイル全体に及ぼさない

[§1.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L36-L38) · [§10.7](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L616-L619)　|　[OSD 2・8](https://opensource.org/osd)

ファイルの冒頭が許諾文で残りがプログラムの場合、除外の単位を配布ファイルと取り違えると、切り出したコードの根拠が失われます。

## 採否を分ける例

許諾文をヘッダーに持つ単一のソースから実装を切り出す。適用済みの実装には §2.2 が残り、ヘッダー自体の改変には §10.5 を使えること。

**代償と留保**　Only が他の条の適用除外を消すと読まれないよう by this definition に限定。第三者コードへの適用権限は別途必要です。

## 英文の差分

内部検討用、未採用。法律家によるレビューは未実施。基点 `cf5664b5e4` の本文で 5,249 → 5,261 語（+12、区切り線より下の空白区切り）。他案と併用する場合は再計測する。

```sh
git apply --check docs/architecture/acd-1.8-trials/edit-options/01-embedded-text.md
```

ACD-INK18-01 · OpenAI Codex（ChatGPT） · AI-generated

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -34,8 +34,9 @@
   1.1  "Dedication" means this document's Sections 1 to 10.
 
   1.2  "Work" means the material the Dedicator applied this Dedication to, in
-       any form and medium, including each separable part but excluding this
-       Dedication's text.
+       any form and medium, including each separable part. Only the text of
+       this Dedication is excluded by this definition, even when embedded in
+       the material.
 
   1.3  "Dedicator" means each person who applies this Dedication, personally or
        through another with that person's authority. For each Dedicator the Work
```
