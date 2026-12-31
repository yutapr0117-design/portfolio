# 1.8 §5.6・2.5(d)　保護された編集物から元作品を取り出す作業を代行できるか

採決前の比較案。[草案 L365–370](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L365-L370)　／　[新規基準 2・3／OSD 8](https://opensource.org/licenses/review-process) ・ [OSD 本文](https://opensource.org/osd)

## 現行の読み

献呈者が別提供する編集物から購入者が元作品を抜き出す場面で、技術者を雇うと抽出の実行者と利用者が分かれる。抽出に対する不行使が、代行だけを理由とする請求にも届くかが読みにくい。

抽出・再利用の実行を他者に委ねる場合も §5.6 の不行使に含める。対象はその編集物中の Work に限定する。

## 置換する英文

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -364,9 +364,10 @@
        the Work, a Covered Right, a Patent Claim, or a claim that Section 2.5(b)
        or 2.5(d) reaches. The Dedicator covenants not to assert rights in that
-       material against extracting or re-utilising what is the Work. The
-       Dedicator waives any power under a law on circumvention to forbid the
-       circumvention of a measure it applies to that material, to the extent the
-       circumvention is done in order to exercise, as to what is the Work, a
-       permission this Dedication gives.
+       material against extracting or re-utilising what is the Work, whether
+       directly or through another person. The Dedicator waives any power under
+       a law on circumvention to forbid the circumvention of a measure it
+       applies to that material, to the extent the circumvention is done in
+       order to exercise, as to what is the Work, a permission this Dedication
+       gives.

 6. LIMITS
```

## 読みを分ける二例

1. 依頼者のために受託者が元のモジュールだけを抽出する。作業を外部に委ねた事実だけで保護が失われない。
2. 依頼と無関係な新規データも受託者が自社用に複製した場合、作業委託の一語をその部分の抗弁には使えない。

## 採用の費用

代行の範囲や適法なアクセスの存否は別途争われる。§5.6 が行為者を限定していない現行文で十分なら増補は不要。

単独適用で本文 5,249 → 5,255 語（+6）。区切り線の下を空白で分割。 条番号は全55項を維持。採用時は [変更一覧](../CHANGES-FROM-1.7.md) に採否と差を記録する。

作成　OpenAI Codex (ChatGPT) · AI-generated（法務審査・採決前）
