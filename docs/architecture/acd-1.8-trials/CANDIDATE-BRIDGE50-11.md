# §5.4(d)　寄与時の追加約定を対象部分に限って扱う

[1.8 試案 §5.4(d) L345–346](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L345-L346) ／ [OSD 9](https://opensource.org/osd) ／ 採決前の比較案。適用中の版、提出対象、採決記録は変えない。

単一の署名欄で投稿パッチの来歴表明と別製品の権利移転を同時に求める場合、about の一語で約定全体を例外にできるかが曖昧になる。

## 原文と置換候補

> a term, asked of the person submitting a Contribution, about that Contribution,

↓

> a term asked of the person submitting a Contribution, only to the extent it concerns that Contribution,

## 境界を分ける事例

- 提出した修正についての来歴表明は §5.4(d) の候補に残す。Work や Result の利用を縛るなら末尾の制限を先に確かめる。
- 同じ文に独立製品の譲渡も含めた場合、その部分をこの例外では救わない。§5.1 の範囲外の契約まで禁止する効果はない。

## 採用の代償と原文を残す理由

複合条項を切り分ける負担が増す。受け手は別製品について常に保護されるわけではない。元から §5.1 の対象外であれば結論は変わらない。

## 本文への差分

基準 9b8e203b5d。区切り線より下の空白区切りで 5249 → 5254 語（+5）。単独適用で計測。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -342,8 +342,9 @@
             or for a service of the Dedicator, in either case not for permission
             to use the Work; or

-       (d)  a term, asked of the person submitting a Contribution, about that
-            Contribution, other than one restricting, or imposing an obligation
+       (d)  a term asked of the person submitting a Contribution, only to the
+            extent it concerns that Contribution, other than one restricting,
+            or imposing an obligation
             in respect of, use of the Work or of any Result.

   5.5  Sections 2.5(d), 5.1, and 5.2 do not reach:
```

OpenAI Codex (ChatGPT) · AI-generated
