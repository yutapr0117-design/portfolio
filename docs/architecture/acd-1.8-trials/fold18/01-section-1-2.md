# §1.2　関数の途中だけを移植した場合に分離可能性を再判定させない

ACD-FOLD18-01 · 採決前の候補 · 作成　OpenAI Codex（ChatGPT） · AI-generated

[草案 §1.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L36-L38) · [関連条文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L142-L149) · [OSD 3](https://opensource.org/osd) · [OSD 8](https://opensource.org/osd)

式の一部を別の処理系へ移すと単独では実行できない。separable を独立実行可能の意味に取ると、最小限の移植ほど許諾根拠が弱くなる。

## 置換案

> including any part, whether separable or not,

**判定例**　元の式の断片と、移植先で初めて書いた接続処理を区別する。前者は単体で動かなくても Work に残し、後者はこの定義だけで取り込まない。

**受け手への影響と反対理由**　受け手には部品を取り出す根拠が増す。一方、同じ断片に及ぶ §5 の約束も広がり、献呈をためらう保守者が出うる。

## 単独で試す差分

基準 `cf5664b5e4`。区切り線以下を空白で数えて 5,249 語 → 5,252 語（+3）。差分を取り出し、基準版で `git apply --check` を実行できる。採用時は別の読み手による反例と採決を経て、変更一覧と本文を同時に更新する。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -36,4 +36,4 @@
   1.2  "Work" means the material the Dedicator applied this Dedication to, in
-       any form and medium, including each separable part but excluding this
-       Dedication's text.
+       any form and medium, including any part, whether separable or not, but
+       excluding this Dedication's text.

```
