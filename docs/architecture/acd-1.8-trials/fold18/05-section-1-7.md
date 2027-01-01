# §1.7　実施料が利用者の選択で初めて発生する特許の支配を判定する

ACD-FOLD18-05 · 採決前の候補 · 作成　OpenAI Codex（ChatGPT） · AI-generated

[草案 §1.7](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L67-L77) · [関連条文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L162) · [新規基準 3](https://opensource.org/licenses/review-process) · [新規基準 6](https://opensource.org/licenses/review-process)

許諾日には支払いがなく、初回出荷時に献呈者が他社へ支払う特許契約では、利用者が出荷する段階で初めて権限の争いが表面化する。

## 置換案

> without breaching a duty to another person or incurring an immediate or contingent obligation to pay that person, to license it

**判定例**　許諾行為が条件付き債務を生むケースを外し、許諾の有無に関係なく支払う年会費は外す理由にしない。§2.5(b) の独立した不行使も確認する。

**受け手への影響と反対理由**　受け手は無償期間中にも積極的な特許許諾を失いうる。後発費用に備えて許諾の範囲を狭めるだけの証拠がなければ現状を維持する。

## 単独で試す差分

基準 `cf5664b5e4`。区切り線以下を空白で数えて 5,249 語 → 5,255 語（+6）。差分を取り出し、基準版で `git apply --check` を実行できる。採用時は別の読み手による反例と採決を経て、変更一覧と本文を同時に更新する。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -69,10 +69,11 @@
        time. The Dedicator controls a claim or right if, and only if, at the
-       time in question, the Dedicator has the right, without breaching an
-       obligation to, or incurring a payment to, another person, to license it
-       as Sections 2.3 and 2.4 state if it is a claim of a patent, and otherwise
-       to make as to it the covenant in Section 2.5. A claim the Dedicator owns,
-       solely or jointly, when applying this Dedication or at any later time
-       remains a Patent Claim after the Dedicator ceases to own it, and a claim
-       of a patent later granted on an application the Dedicator owned or
-       controlled at such a time is a Patent Claim.
+       time in question, the Dedicator has the right, without breaching a duty
+       to another person or incurring an immediate or contingent obligation to
+       pay that person, to license it as Sections 2.3 and 2.4 state if it is a
+       claim of a patent, and otherwise to make as to it the covenant in
+       Section 2.5. A claim the Dedicator owns, solely or jointly, when
+       applying this Dedication or at any later time remains a Patent Claim
+       after the Dedicator ceases to own it, and a claim of a patent later
+       granted on an application the Dedicator owned or controlled at such a
+       time is a Patent Claim.

```
