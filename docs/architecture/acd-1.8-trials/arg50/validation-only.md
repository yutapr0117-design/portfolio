# 1.8 §1.9・1.10　学習に使わない性能比較の禁止も留保に当たるか

採決前の比較案。[草案 L91–96](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L91-L96)　／　[新規基準 3・7／OSD 6](https://opensource.org/licenses/review-process) ・ [OSD 本文](https://opensource.org/osd)

## 現行の読み

§1.9 は evaluate を含むが、§1.10 は development で止まる。完成モデルの調達比較だけを拒む権利者の信号が §3.1 の撤回対象に入るかは、§2.2 の利用許諾とは別に残る。

開発とは独立の評価を明記し、変更しないモデル同士を比べる場合も留保の定義に含める。

## 置換する英文

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -92,7 +92,7 @@
        protocol elements, signals and contractual terms) whereby a rightsholder
        purports to withhold, or opt out of, permission for text and data mining
-       or for the development of a machine learning model. Reservations include
-       those under Article 4(3) of Directive (EU) 2019/790 or laws of similar
-       effect.
+       or for the development or evaluation of a machine learning model.
+       Reservations include those under Article 4(3) of Directive (EU) 2019/790
+       or laws of similar effect.

   1.11 "Contribution" means any material intentionally submitted, by or on
```

## 読みを分ける二例

1. 献呈者が評価用データの掲載欄でモデルの性能比較だけを権利上拒む。再訓練がなくても §3.1 で扱う。
2. ベンチマークに不向きだという品質の警告は、権利上の許可を留保していない。それ自体は撤回しない。

## 採用の費用

比較試験への留保も取り下げる負担が増す。外部評価サービスを使わせる義務や試験に関する法令の免除は生まれない。

単独適用で本文 5,249 → 5,251 語（+2）。区切り線の下を空白で分割。 条番号は全55項を維持。採用時は [変更一覧](../CHANGES-FROM-1.7.md) に採否と差を記録する。

作成　OpenAI Codex (ChatGPT) · AI-generated（法務審査・採決前）
