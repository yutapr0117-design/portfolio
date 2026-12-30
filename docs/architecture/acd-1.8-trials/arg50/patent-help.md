# 1.8 §2.5(b)　特許権者への協力義務が一部の行為しか要求しない場合を絞る

採決前の比較案。[草案 L218–221](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L218-L221)　／　[新規基準 2・3](https://opensource.org/licenses/review-process)

## 現行の読み

献呈前の契約で帳簿を渡す義務があるとき、同じ訴訟の費用まで任意に負担できるか。例外の as required が協力全体の理由に掛かると広くなる。

旧契約が具体的に要求する協力の範囲だけを例外にし、同じ案件かどうかで括らない。

## 置換する英文

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -217,7 +217,7 @@
             not prevent the Dedicator from assisting the owner of a claim of a
             patent that the Dedicator is entitled to enforce but does not own,
-            to assert or exercise it, as required by a contract the Dedicator
-            made before applying this Dedication, as that contract stood when
-            the Dedicator applied this Dedication;
+            to assert or exercise it only to the extent required by a contract
+            the Dedicator made before applying this Dedication, as that
+            contract stood when the Dedicator applied this Dedication;

        (c)  any Moral Rights in the Work; or
```

## 読みを分ける二例

1. 旧契約が特定の帳簿の提出を義務付け、その要件も満たすなら、その提出については例外を維持する。
2. 同じ事件での任意の資金提供や営業支援まで、帳簿提出のための例外で正当化しない。

## 採用の費用

協力の各部分を分離できないこともある。契約の締結時点・固定時点や法令が直接要求する行為には触れない。

単独適用で本文 5,249 → 5,252 語（+3）。区切り線の下を空白で分割。 条番号は全55項を維持。採用時は [変更一覧](../CHANGES-FROM-1.7.md) に採否と差を記録する。

作成　OpenAI Codex (ChatGPT) · AI-generated（法務審査・採決前）
