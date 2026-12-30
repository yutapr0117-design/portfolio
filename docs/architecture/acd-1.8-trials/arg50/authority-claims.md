# 1.8 §2.5(d)・6.1　他人が献呈者を通じて持つ請求と、その人自身の独立した請求を分ける

採決前の比較案。[草案 L229–231](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L229-L231)　／　[新規基準 2・3](https://opensource.org/licenses/review-process)

## 現行の読み

一人の承継人が、取得した請求権と本人の肖像についての固有の請求権を同時に持つ。holds through の対象を一人の請求全体で捉えると §6.1 の第三者留保との境が崩れる。

献呈者から由来する範囲を明記する。訴状のまとめ方や請求者の同一性で射程を変えない。

## 置換する英文

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -227,7 +227,7 @@
             wrongful, or as without legal basis, by reason of its being such a
             use or of what the Work contains, including claims under a right of
-            privacy, publicity, or personality. Paragraph (d) reaches only a
-            claim that the Dedicator holds or controls, or that another person
-            holds through the Dedicator.
+            privacy, publicity, or personality. Paragraph (d) reaches a claim
+            only to the extent the Dedicator holds or controls it or another
+            person holds it through the Dedicator.

   2.6  Moral Rights. The Dedicator waives all the Dedicator's Moral Rights in
```

## 読みを分ける二例

1. 承継人が献呈者から得た請求の範囲では、別の固有請求と同時に主張しても約束の射程を失わない。
2. 同じ映像に映る承継人自身の固有の権利を、譲受の事実だけで不行使の対象にしない。§6.4 の許可も生じない。

## 採用の費用

不可分な救済の配分は本文では決められない。独立した第三者の権利を拡張する根拠としても使わない。

単独適用で本文 5,249 → 5,252 語（+3）。区切り線の下を空白で分割。 条番号は全55項を維持。採用時は [変更一覧](../CHANGES-FROM-1.7.md) に採否と差を記録する。

作成　OpenAI Codex (ChatGPT) · AI-generated（法務審査・採決前）
