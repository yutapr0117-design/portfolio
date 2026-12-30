# 1.8 §2.3(b)　反例として与えたコードと、学習で獲得した逆の機能を区別する

採決前の比較案。[草案 L173–174](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L173-L174)　／　[新規基準 3・7](https://opensource.org/licenses/review-process)

## 現行の読み

危険な実装を負例として入力し、その実装にはない修復法をモデルが出した。処理の事実だけでは足りないが、負例が実際に学習に効いた場合の因果関係は残る。

単に避けるべき挙動を教えた事実だけで、代替実装の特許まで対象にしない。正の教示が別にある経路を残す。

## 置換する英文

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -172,5 +172,6 @@
             or with other material, however much or little of the Work was used.
             A feature is not learned or extracted from the Work merely because
-            the Work was processed, or was the starting point for what was made.
+            the Work was processed, was the starting point for what was made,
+            or showed what behaviour to avoid.

        Where the Dedicator applies this Dedication to a Contribution only as
```

## 読みを分ける二例

1. 欠陥の再現データしかない。更新を促したというだけでは、別資料にある修復アルゴリズムをそのデータから学んだことにしない。
2. 同じ Work の失敗例に具体的な修復手順も添えてあれば、手順自体を教えたという入口は残る。§2.3(a) の成立も独立に見る。

## 採用の費用

誤りの集合だけから有用な特徴を抽出した場合には線引きが難しい。負例を一律に外す読みが残るなら採らず、現行の限界として開示する。

単独適用で本文 5,249 → 5,254 語（+5）。区切り線の下を空白で分割。 条番号は全55項を維持。採用時は [変更一覧](../CHANGES-FROM-1.7.md) に採否と差を記録する。

作成　OpenAI Codex (ChatGPT) · AI-generated（法務審査・採決前）
