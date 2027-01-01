# §5.5(b)　サービスの取得頻度制限がダウンロード済みの複製へ移らないようにする

[1.8 草案 §5.5(b)・L354–357](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L354-L357) · ACD-CUT18-32 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[OSD 1・自由な再配布](https://opensource.org/osd) / [OSD 10・技術中立性](https://opensource.org/osd) / [新規基準 5・全適用形態での OSD 適合](https://opensource.org/licenses/review-process)

## 読みが分かれる点

同じサービスが実行結果とソースアーカイブを返すと、サービス側の例外が利用者の手元での複製頻度にまで伸びる読みが生じる。

## 提案

サービスが渡したコピーの取扱いを独立の文にし、取得頻度の例外をそのサービスからの取得だけに限定する。

## 境界事例

A server permits one download per hour. A recipient makes ten local copies and mirrors them. A cap on those copies cannot be defended as a cap on retrieval from that server.

## 採否と受け手への影響

アクセス制御一般を認める規則にはしない。複製の取得条件が事実上の提供拒否になる閾値はこの条項でも定まらない。

## 試作用差分

本文 5,249 → 5,251 語（+2）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -354,5 +354,5 @@
        (b)  terms or measures the Dedicator applies to that material or to a
-            service through which the Dedicator runs the Work for others, other
-            than as to a copy of the Work that the service provides, except a
-            term limiting only the rate of obtaining it.
+            service through which the Dedicator runs the Work for others. For a
+            copy of the Work the service supplies, this exception covers only a
+            term limiting the rate of obtaining that copy from the service.

```
