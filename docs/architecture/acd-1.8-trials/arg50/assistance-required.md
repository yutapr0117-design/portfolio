# 1.8 §8.2(c)　法が一部の協力だけを求めた場合に責任制限が戻る範囲を絞る

採決前の比較案。[草案 L477–480](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L477-L480)　／　[新規基準 2・3](https://opensource.org/licenses/review-process)

## 現行の読み

記録の提出は命令されたが、侵害主張への任意の分析支援も同じ便で行った。§8.2(c) は other than as the law requires の掛かる単位が支援全体なのか部分なのかを示さない。

強制された範囲にだけ限定を戻す。違反の有無を判断する段階と、金銭責任を制限する段階を分ける。

## 置換する英文

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -475,8 +475,8 @@
        (b)  any other liability that the law does not permit to be limited; or

-       (c)  liability for asserting a claim or exercising a right, or, other
-            than as the law requires, authorising or assisting another person to
-            do either, in breach of Section 2.5, 5.1, 5.2, 5.3, or 5.6, or for a
-            breach of a covenant in Section 3.1, 5.1, or 7.5.
+       (c)  liability for asserting a claim or exercising a right, or, except
+            to the extent required by law, authorising or assisting another
+            person to do either, in breach of Section 2.5, 5.1, 5.2, 5.3, or
+            5.6, or for a breach of a covenant in Section 3.1, 5.1, or 7.5.

        Section 8.2 does not limit an order to perform a covenant or undertaking
```

## 読みを分ける二例

1. 命令どおりの記録提出だけなら、当該の協力を §8.2(c) の理由だけで責任制限から除かない。
2. 任意の追加分析が §2.5 に違反するなら、同じ送付状で提出した事実で追加分まで強制扱いしない。

## 採用の費用

法律上必須の協力と自発的な協力を分ける費用が増える。損害の発生や責任自体の成立を定めず、§8.2(a)(b) も維持する。

単独適用で本文 5,249 → 5,250 語（+1）。区切り線の下を空白で分割。 条番号は全55項を維持。採用時は [変更一覧](../CHANGES-FROM-1.7.md) に採否と差を記録する。

作成　OpenAI Codex (ChatGPT) · AI-generated（法務審査・採決前）
