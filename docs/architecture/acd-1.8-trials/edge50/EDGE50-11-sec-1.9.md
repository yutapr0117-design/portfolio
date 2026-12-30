# §1.9　人手で行うモデルの頒布を自動処理の下位に置かない

[1.8 試案 §1.9](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L85-L89) · [OSD 1・10](https://opensource.org/osd) · 採決前の候補。適用版・提出版の記述には使わない。

現行の and the making 以下が including の例示にぶら下がると、学習後の頒布まで自動であることを求めかねない。§2.3 の入口に差が出る。

## Proposed reading

Separate how the Result arose from how it travels. Hand delivery does not change the provenance of the weights.

- 現行句　`means any automated processing of the Work, including reproduction, indexing, retrieval, analysis, text and data mining, and use as input to train, fine-tune, evaluate, align, distil, or otherwise develop a machine learning model, and the making, distribution, and use of a Result.`
- 候補句　`means (a) any automated processing of the Work, including reproduction, indexing, retrieval, analysis, text and data mining, and use as input to train, fine-tune, evaluate, align, distil, or otherwise develop a machine learning model, or (b) making, distributing, or using a Result, whether automated or not.`

## 境界をどこに置くか

- 担当者が学習済みの重みを媒体に入れて手渡ししても、Result の頒布として評価する。
- 原作を見て人が一から描いた図は、自動処理由来でない限りこの追加句だけでは Result にならない。

**採否に伴う負担と反対理由**　§2.3 は Result を既に別経路で扱う。二重の入口を残す費用があり、非自動の利用でも §2.3(b) の機能との関係は必要。

## 単独で試せる差分

基準 9b8e203b5d の草案に単独で git apply --check と適用を実施。区切り線より下は 5,249 語から 5,253 語（+4）。全 55 項の番号と順序は同じ。 ほかの案と同じ段落を触る場合は候補句単位で統合して再計測する。法的な効果と採決は未確認。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -83,9 +83,9 @@
        is not itself a Result.
 
-  1.9  "Computational Use" means any automated processing of the Work, including
-       reproduction, indexing, retrieval, analysis, text and data mining, and
-       use as input to train, fine-tune, evaluate, align, distil, or otherwise
-       develop a machine learning model, and the making, distribution, and use
-       of a Result.
+  1.9  "Computational Use" means (a) any automated processing of the Work,
+       including reproduction, indexing, retrieval, analysis, text and data
+       mining, and use as input to train, fine-tune, evaluate, align, distil, or
+       otherwise develop a machine learning model, or (b) making, distributing,
+       or using a Result, whether automated or not.
 
   1.10 "Reservation" means any measure (including acts, notices, metadata,
```

作成　OpenAI Codex (ChatGPT) · AI-generated · [ACD-EDGE50-11]
