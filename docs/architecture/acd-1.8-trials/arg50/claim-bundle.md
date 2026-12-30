# 1.8 §1.7　特許一件の中で許諾権限を請求項別に判定する

採決前の比較案。[草案 L67–77](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L67-L77)　／　[新規基準 1・3](https://opensource.org/licenses/review-process)

## 現行の読み

他社が特許を所有し、献呈者には請求項1の許諾権限しかない。冒頭の claims of patents that が特許全体の支配を要求すると、後続の claim 単位の判定に入れない。

所有の対象を特許、支配の対象を個々の請求項として書き分け、時点を両方に掛ける。

## 置換する英文

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -65,15 +65,16 @@
        Dedicator ceases to hold it.

-  1.7  "Patent Claims" means claims of patents that the Dedicator owns, solely
-       or jointly, or controls, when applying this Dedication or at any later
-       time. The Dedicator controls a claim or right if, and only if, at the
-       time in question, the Dedicator has the right, without breaching an
-       obligation to, or incurring a payment to, another person, to license it
-       as Sections 2.3 and 2.4 state if it is a claim of a patent, and otherwise
-       to make as to it the covenant in Section 2.5. A claim the Dedicator owns,
-       solely or jointly, when applying this Dedication or at any later time
-       remains a Patent Claim after the Dedicator ceases to own it, and a claim
-       of a patent later granted on an application the Dedicator owned or
-       controlled at such a time is a Patent Claim.
+  1.7  "Patent Claims" means claims for which, when applying this Dedication or
+       at any later time, the Dedicator owns the patent solely or jointly or
+       controls the claim. The Dedicator controls a claim or right if, and only
+       if, at the time in question, the Dedicator has the right, without
+       breaching an obligation to, or incurring a payment to, another person,
+       to license it as Sections 2.3 and 2.4 state if it is a claim of a
+       patent, and otherwise to make as to it the covenant in Section 2.5. A
+       claim the Dedicator owns, solely or jointly, when applying this
+       Dedication or at any later time remains a Patent Claim after the
+       Dedicator ceases to own it, and a claim of a patent later granted on an
+       application the Dedicator owned or controlled at such a time is a Patent
+       Claim.

   1.8  "Result" means any model, parameter set, weight, embedding, output, or
```

## 読みを分ける二例

1. 請求項1だけを §§2.3–2.4 どおりに許諾できる場合、その項だけを入口に通す。実施との関係は別に判定する。
2. 請求項2の許諾には他社の同意が必要で未取得なら、1の支配から2の許諾を推定しない。特許を共有する場合の所有ルートは残す。

## 採用の費用

従来は特許全体の支配が必要だったと読む相手には不行使の対象も広がる。各行為に分けた部分許諾を認める変更は含めない。

単独適用で本文 5,249 → 5,252 語（+3）。区切り線の下を空白で分割。 条番号は全55項を維持。採用時は [変更一覧](../CHANGES-FROM-1.7.md) に採否と差を記録する。

作成　OpenAI Codex (ChatGPT) · AI-generated（法務審査・採決前）
