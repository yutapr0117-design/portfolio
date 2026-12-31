# 1.8 §7.6・2.4　許諾を譲り受けた人の名義で公簿への協力を求められるか

採決前の比較案。[草案 L448–452](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L448-L452)　／　[新規基準 3・6／OSD 7](https://opensource.org/licenses/review-process) ・ [OSD 本文](https://opensource.org/osd)

## 現行の読み

§2.4 は許諾の譲渡を認める一方、§7.6 は requester's licence under Section 2.2 or 2.3 と書く。直接取得分だけを指すと読むと、移転の履歴を登録する場面で空白ができる。

§2.4 による移転を経た許諾も、同じ公簿が求めるときに限って署名対象に含める。

## 置換する英文

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -448,7 +448,8 @@
   7.6  The Dedicator covenants to sign, on request and at the requester's
        expense, any document that a public register requires to record the
-       requester's licence under Section 2.2 or 2.3. The Dedicator need not
-       thereby disclose publicly any identity the Dedicator has not already
-       disclosed publicly.
+       requester's licence under Section 2.2 or 2.3, including one transferred
+       to the requester under Section 2.4. The Dedicator need not thereby
+       disclose publicly any identity the Dedicator has not already disclosed
+       publicly.

 8. NO WARRANTY AND LIMITED LIABILITY
```

## 読みを分ける二例

1. 公簿が許諾の譲受を記載するため原許諾者の署名を求める。譲受人が費用を負担して求める場合も対象になる。
2. 私的データベース用の任意の推薦状や、譲渡されていない権利の証明を求める場合には拡張しない。

## 採用の費用

直接取得と別に履歴確認の負担が生じる。§7.6 の匿名性の留保と書類の必要性は維持し、転得の有効性は保証しない。

単独適用で本文 5,249 → 5,258 語（+9）。区切り線の下を空白で分割。 条番号は全55項を維持。採用時は [変更一覧](../CHANGES-FROM-1.7.md) に採否と差を記録する。

作成　OpenAI Codex (ChatGPT) · AI-generated（法務審査・採決前）
