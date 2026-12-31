# 1.8 §9.2・2.7　一部だけが自立しない場合に、どこまで切り離すかを明示する

採決前の比較案。[草案 L495–500](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L495-L500)　／　[新規基準 3・5](https://opensource.org/licenses/review-process)

## 現行の読み

無効な語だけでは独立した約束にならないとき、§9.2 の切離し単位を条全体に広げると、同じ条の別の許しまで失い得る。最小限の修復という指示は切離しにも及ぶのか。

修復不能の場合も、独立性を保てる最小部分に限定して当該法域で切り離す。条件句だけ消して無条件の権利に変えない。

## 置換する英文

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -497,6 +497,7 @@
        little as necessary for validity and enforceability while preserving its
        purpose. Reformation narrows Your permissions only as that jurisdiction
-       requires. If it cannot be reformed, it is treated as severed there only.
-       The rest remains fully effective everywhere.
+       requires. If reformation is impossible, sever in that jurisdiction only
+       the smallest independently operable part that includes the invalid or
+       unenforceable provision. The rest remains fully effective everywhere.

   9.3  This Dedication specifies neither governing law nor forum. This English
```

## 読みを分ける二例

1. §2.6 の一つの同意だけが無効で、放棄は単独で有効と仮定する。同じ項にあるだけで放棄を一緒に落とさない。
2. 限定句を削ると対象が別物になる場合、その句だけを機械的に除去せず、独立できる単位まで戻る。

## 採用の費用

何が自立するかを決める判断は残る。強行法がより広い範囲の無効を要求する場合を覆す約束にはしない。

単独適用で本文 5,249 → 5,258 語（+9）。区切り線の下を空白で分割。 条番号は全55項を維持。採用時は [変更一覧](../CHANGES-FROM-1.7.md) に採否と差を記録する。

作成　OpenAI Codex (ChatGPT) · AI-generated（法務審査・採決前）
