# §1.6　権利の移転後も残る分類と存続期間の区別

[§1.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L61-L65) · [§2.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L183-L190)　|　[新規基準 3](https://opensource.org/licenses/review-process)

分類が残るという文が、満了した権利の存続まで約束するように読めると、公有領域と許諾の説明が食い違います。

## 採否を分ける例

譲渡後に権利が満了し、その後に法令で回復した場合を分ける。満了中の権利を創設せず、回復時の §2.4 の文言を残せること。

**代償と留保**　満了と回復の時期は適用法に委ねます。分類が続くことから、上流許諾の終了後も全てを行使できると推論することはできません。

## 英文の差分

内部検討用、未採用。法律家によるレビューは未実施。基点 `cf5664b5e4` の本文で 5,249 → 5,245 語（-4、区切り線より下の空白区切り）。他案と併用する場合は再計測する。

```sh
git apply --check docs/architecture/acd-1.8-trials/edit-options/04-expired-right.md
```

ACD-INK18-04 · OpenAI Codex（ChatGPT） · AI-generated

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -58,11 +58,11 @@
        later hold anywhere, whether or not presently known or subsisting. These
        include copyright, rights in performances, recordings and broadcasts, sui
        generis database rights, rights against unfair extraction, and any
-       similar right. Covered Rights exclude patent rights, Moral Rights, rights
-       in trademarks and names, and data protection, privacy, publicity and
-       personality rights. A right that is a Covered Right when the Dedicator
-       applies this Dedication or at any later time remains one after the
-       Dedicator ceases to hold it.
+       similar right. Covered Rights exclude patent rights, Moral Rights,
+       rights in trademarks and names, and data protection, privacy, publicity
+       and personality rights. A Covered Right at or after application remains
+       one even if the Dedicator ceases to hold it. This does not extend its
+       term.
 
   1.7  "Patent Claims" means claims of patents that the Dedicator owns, solely
        or jointly, or controls, when applying this Dedication or at any later
```
