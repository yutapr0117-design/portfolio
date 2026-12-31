# 1.8 §7.2(c)・6.3　遺族のうち人格権の一部だけを行使できる人の拘束を限定する

採決前の比較案。[草案 L422–426](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L422-L426)　／　[新規基準 1・3](https://opensource.org/licenses/review-process)

## 現行の読み

死後の氏名表示だけを守れる者と同一性を守れる者が分かれた場合、§7.2(c) が一人を名指した時点で両方の権能について拘束するようにも読める。

死後の行使権限に対応する限りで各人を拘束する。どの権能を誰に与えるかは決めない。

## 置換する英文

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -422,7 +422,7 @@
        (c)  for Sections 2.5(c) and 2.6, anyone entitled, however that
             entitlement arose, to exercise or enforce after the Dedicator's
-            death or dissolution the Dedicator's Moral Rights in the Work or any
-            protection of the Dedicator's personal interests as author or
-            performer; and
+            death or dissolution the Dedicator's Moral Rights in the Work or
+            any protection of the Dedicator's personal interests as author or
+            performer, to the extent of that entitlement; and

        (d)  any trustee, receiver, or similar officer of the Dedicator or its
```

## 読みを分ける二例

1. 氏名表示について行使できる者には、その範囲で §2.5(c) と §2.6 を適用する。
2. 別人だけが同一性を保護できるなら、最初の人についての判断をそのまま流用しない。虚偽表示の例外も維持する。

## 採用の費用

権能が一体として扱われる場合は分解の手間だけが増え得る。法が認める最大限という §7.2 の限界を残す。

単独適用で本文 5,249 → 5,255 語（+6）。区切り線の下を空白で分割。 条番号は全55項を維持。採用時は [変更一覧](../CHANGES-FROM-1.7.md) に採否と差を記録する。

作成　OpenAI Codex (ChatGPT) · AI-generated（法務審査・採決前）
