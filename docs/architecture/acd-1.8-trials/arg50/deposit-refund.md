# 1.8 §5.4(c)　再配布しなかったときだけ返す預り金を複製代金から除く

採決前の比較案。[草案 L341–343](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L341-L343)　／　[新規基準 3・5／OSD 1](https://opensource.org/licenses/review-process) ・ [OSD 本文](https://opensource.org/osd)

## 現行の読み

媒体代を一度受け取り、一定期間コピーを再配布しないと返金する。取得時の支払いだけを見ると複製代金に見えるが、再配布した人だけが最終的に負担する。

支払いの名目にかかわらず、許された利用を控えることに連動する返金を例外から外す。

## 置換する英文

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -340,6 +340,7 @@

        (c)  a payment You agreed to make for a copy that the Dedicator provides
-            or for a service of the Dedicator, in either case not for permission
-            to use the Work; or
+            or for a service of the Dedicator, in either case neither for
+            permission to use the Work nor refundable on condition that You
+            refrain from a permitted use of the Work; or

        (d)  a term, asked of the person submitting a Contribution, about that
```

## 読みを分ける二例

1. 記録媒体を物理的に返却すれば、複製・再配布していても全額戻る。利用を控えることを求めていない。
2. 同じ媒体の返却に加え、再配布しなかったとの申告を返金要件にすると §5.4(c) でその要件を守れない。

## 採用の費用

有償サポートの解約や未使用サービスの精算まで巻き込まないよう、対象を Work の許された利用に限定する。返金請求権自体を作る案ではない。

単独適用で本文 5,249 → 5,263 語（+14）。区切り線の下を空白で分割。 条番号は全55項を維持。採用時は [変更一覧](../CHANGES-FROM-1.7.md) に採否と差を記録する。

作成　OpenAI Codex (ChatGPT) · AI-generated（法務審査・採決前）
