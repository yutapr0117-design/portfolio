# §1.7　特許の支配を判定するときの循環参照

[§1.7](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L69-L74) · [§2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L162)　|　[新規基準 3・6](https://opensource.org/licenses/review-process)

§1.7 の支配判定が §2.3 を参照し、§2.3 が再び支配を求めます。許諾能力を測る段階でどの条件を外すかを指定します。

## 採否を分ける例

無償で自社利用だけを許せる者と、移転・再許諾まで許せる者を比べる。前者が §2.4 の要件を飛ばして支配者にならないこと。

**代償と留保**　仮定は定義内だけです。§2.3 の実際の許諾で支配要件を落とすと第三者特許に及ぶので、その読みが残れば採りません。

## 英文の差分

内部検討用、未採用。法律家によるレビューは未実施。基点 `cf5664b5e4` の本文で 5,249 → 5,251 語（+2、区切り線より下の空白区切り）。他案と併用する場合は再計測する。

```sh
git apply --check docs/architecture/acd-1.8-trials/edit-options/05-control-test.md
```

ACD-INK18-05 · OpenAI Codex（ChatGPT） · AI-generated

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -68,10 +68,11 @@
        or jointly, or controls, when applying this Dedication or at any later
        time. The Dedicator controls a claim or right if, and only if, at the
        time in question, the Dedicator has the right, without breaching an
-       obligation to, or incurring a payment to, another person, to license it
-       as Sections 2.3 and 2.4 state if it is a claim of a patent, and otherwise
-       to make as to it the covenant in Section 2.5. A claim the Dedicator owns,
-       solely or jointly, when applying this Dedication or at any later time
+       obligation to, or incurring a payment to, another person, to grant the
+       licence in Sections 2.3 and 2.4 for a patent claim (disregarding the
+       control test in Section 2.3), or to give the Section 2.5 covenant for
+       any other right. A claim the Dedicator owns, solely or jointly, when
+       applying this Dedication or at any later time
        remains a Patent Claim after the Dedicator ceases to own it, and a claim
        of a patent later granted on an application the Dedicator owned or
        controlled at such a time is a Patent Claim.
```
