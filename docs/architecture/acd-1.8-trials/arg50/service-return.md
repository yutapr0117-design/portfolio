# 1.8 §5.5(b)・5.6　利用者が持ち込んだソースをサービスが返す場合も写しとして保護する

採決前の比較案。[草案 L354–357](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L354-L357)　／　[新規基準 5／OSD 2・8](https://opensource.org/licenses/review-process) ・ [OSD 本文](https://opensource.org/osd)

## 現行の読み

ビルドサービスから受け取るアーカイブには、運営者が用意した Work と依頼者が渡した同一のソースがあり得る。provides が運営者を出所とするものだけなら、返却分だけ利用規約に取り込まれ得る。

サービスが手元に返した写しも扱う。入力元を変えただけで取得後の制限が変わらないようにする。

## 置換する英文

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -354,6 +354,6 @@
        (b)  terms or measures the Dedicator applies to that material or to a
             service through which the Dedicator runs the Work for others, other
-            than as to a copy of the Work that the service provides, except a
-            term limiting only the rate of obtaining it.
+            than as to a copy of the Work that the service provides or returns,
+            except a term limiting only the rate of obtaining it.

   5.6  Section 5.5 applies even to Computational Use of that material or
```

## 読みを分ける二例

1. 預けた元のソースがビルド結果と同梱されて返る。自分で持ち込んだことだけで、返却されたソースに再配布禁止を課せない。
2. 入力を保持したまま診断結果の数値だけを返した場合、返した数値を当然に Work の写しとは扱わない。

## 採用の費用

サーバ内にしかない一時複製は別問題のまま。利用者のアップロードを保存し返す費用や、安全な削除を義務付けるものでもない。

単独適用で本文 5,249 → 5,251 語（+2）。区切り線の下を空白で分割。 条番号は全55項を維持。採用時は [変更一覧](../CHANGES-FROM-1.7.md) に採否と差を記録する。

作成　OpenAI Codex (ChatGPT) · AI-generated（法務審査・採決前）
