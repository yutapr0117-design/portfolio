# 1.8 §3.1・6.1　共同配信の一つの信号を、権限の及ぶ部分だけについて読む

採決前の比較案。[草案 L252–259](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L252-L259)　／　[新規基準 3・5／OSD 5](https://opensource.org/licenses/review-process) ・ [OSD 本文](https://opensource.org/osd)

## 現行の読み

一つの留保信号が同じデータに関する二者の権利を示す。whoever placed it の文は受け手を保護する一方、共同保有する他人の持分まで無視せよという読みを誘う。

信号の設置者は問わず、否定される効果を献呈者が開放できる範囲に限る。後段の撤回権限とは分ける。

## 置換する英文

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -254,8 +254,9 @@
        element, header, robots directive, or other signal associated with the
        Work, whoever placed it, is to be read as a Reservation of the Covered
-       Rights or Patent Claims. The Dedicator withdraws any Reservation in
-       respect of the Work that the Dedicator has the power to withdraw
-       otherwise than solely as another person's representative, whenever made,
-       and disclaims reliance on every Reservation in respect of the Work.
+       Rights or Patent Claims to the extent the Dedicator can permit the use
+       in question. The Dedicator withdraws any Reservation in respect of the
+       Work that the Dedicator has the power to withdraw otherwise than solely
+       as another person's representative, whenever made, and disclaims
+       reliance on every Reservation in respect of the Work.

   3.2  The Dedicator makes no representation that any right subsists in any part
```

## 読みを分ける二例

1. 他人がヘッダーを置いても、それだけで献呈者の許諾可能な権利に機械学習の例外が生じない。
2. 同じヘッダーが非参加者の持分を示すとき、その別の持分についても信号を無効と決めつけない。

## 採用の費用

何を開放できたかの確認費用が増す。非支配の請求項にも及び得る §2.5(b) の不行使は別に残るので、これを許諾の有無だけで切らない。

単独適用で本文 5,249 → 5,260 語（+11）。区切り線の下を空白で分割。 条番号は全55項を維持。採用時は [変更一覧](../CHANGES-FROM-1.7.md) に採否と差を記録する。

作成　OpenAI Codex (ChatGPT) · AI-generated（法務審査・採決前）
