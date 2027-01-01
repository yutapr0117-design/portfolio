# §1.6　情報の秘密性を理由とする請求と独立の守秘約束を切り分ける

ACD-FOLD18-04 · 採決前の候補 · 作成　OpenAI Codex（ChatGPT） · AI-generated

[草案 §1.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L57-L65) · [関連条文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L225-L231) · [新規基準 3](https://opensource.org/licenses/review-process) · [OSD 6](https://opensource.org/osd)

公開された実装に対し、献呈者が情報の秘密性だけを理由に再利用を争うと、包括定義と §2.5(d) のどちらに依拠できるかで救済が変わる。

## 置換案

> rights against unfair extraction or misuse of confidential information in the Work, and similar rights

**判定例**　公開コード内の情報について献呈者が持つ権利と、別途開示した非公開の運用記録を区別する。第三者の秘密も §6.1 の外へ出さない。

**受け手への影響と反対理由**　受け手には不行使に加えて積極的許諾の根拠が増える。広く読むと秘密提供時の約束に触れ、公開を妨げる。契約請求まで放棄する読みが残れば採らない。

## 単独で試す差分

基準 `cf5664b5e4`。区切り線以下を空白で数えて 5,249 語 → 5,256 語（+7）。差分を取り出し、基準版で `git apply --check` を実行できる。採用時は別の読み手による反例と採決を経て、変更一覧と本文を同時に更新する。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -56,11 +56,12 @@

-  1.6  "Covered Rights" means every right in the Work the Dedicator holds or may
-       later hold anywhere, whether or not presently known or subsisting. These
-       include copyright, rights in performances, recordings and broadcasts, sui
-       generis database rights, rights against unfair extraction, and any
-       similar right. Covered Rights exclude patent rights, Moral Rights, rights
-       in trademarks and names, and data protection, privacy, publicity and
-       personality rights. A right that is a Covered Right when the Dedicator
-       applies this Dedication or at any later time remains one after the
-       Dedicator ceases to hold it.
+  1.6  "Covered Rights" means every right in the Work the Dedicator holds or
+       may later hold anywhere, whether or not presently known or subsisting.
+       These include copyright, rights in performances, recordings and
+       broadcasts, sui generis database rights, rights against unfair
+       extraction or misuse of confidential information in the Work, and
+       similar rights. Covered Rights exclude patent rights, Moral Rights,
+       rights in trademarks and names, and data protection, privacy, publicity
+       and personality rights. A right that is a Covered Right when the
+       Dedicator applies this Dedication or at any later time remains one after
+       the Dedicator ceases to hold it.

```
