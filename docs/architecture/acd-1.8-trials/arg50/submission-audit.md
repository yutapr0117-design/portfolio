# 1.8 §5.4(d)　寄与時の保証で、提出者の過去の利用に遡って制限を設けられるか

採決前の比較案。[草案 L345–347](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L345-L347)　／　[新規基準 6／OSD 6](https://opensource.org/licenses/review-process) ・ [OSD 本文](https://opensource.org/osd)

## 現行の読み

寄与受入条件として、過去に Work を営利利用していないとの表明を求める。将来の行為を禁止する条項だけを制限と捉えると、既に利用した人にだけ不利益を設けられる。

過去の利用に関する義務も例外から外す。提出権限と過去の利用目的を分ける。

## 置換する英文

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -345,5 +345,6 @@
        (d)  a term, asked of the person submitting a Contribution, about that
             Contribution, other than one restricting, or imposing an obligation
-            in respect of, use of the Work or of any Result.
+            in respect of, past, present or future use of the Work or of any
+            Result.

   5.5  Sections 2.5(d), 5.1, and 5.2 do not reach:
```

## 読みを分ける二例

1. 寄与者が投稿する修正の権利を持つかを確認する条項は、過去の Work の利用に関する義務とは限らない。
2. 権限と無関係に、過去の Work の商用利用がなかったことを保証させる条項は §5.4(d) だけでは救わない。

## 採用の費用

来歴確認のための正当な質問にも影響し得る。§10.4 が受入れを義務付けないことは維持し、質問しただけで違反とは扱わない。

単独適用で本文 5,249 → 5,253 語（+4）。区切り線の下を空白で分割。 条番号は全55項を維持。採用時は [変更一覧](../CHANGES-FROM-1.7.md) に採否と差を記録する。

作成　OpenAI Codex (ChatGPT) · AI-generated（法務審査・採決前）
