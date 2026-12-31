# ACD 1.8 試案　§7.6 登録に必要な署名後の書類を誰へ渡すか明記する

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L448-L452) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L149-L152) · [新規基準6](https://opensource.org/licenses/review-process)

## 争点

署名だけして書類を保持すると、署名義務を形式上満たしても申請者が登録できません。登録機関への直送が必須の手続も区別します。

## 英文案（本文 +12 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -446,9 +446,10 @@
        Section 5.6 describes, only subject to this Dedication.

-  7.6  The Dedicator covenants to sign, on request and at the requester's
-       expense, any document that a public register requires to record the
-       requester's licence under Section 2.2 or 2.3. The Dedicator need not
-       thereby disclose publicly any identity the Dedicator has not already
-       disclosed publicly.
+  7.6  The Dedicator covenants, on request and at the requester's expense, to
+       sign any document a public register requires to record the requester's
+       licence under Section 2.2 or 2.3 and to deliver it to the requester
+       or, if required, to the register. The Dedicator need not thereby
+       disclose publicly any identity the Dedicator has not already disclosed
+       publicly.

 8. NO WARRANTY AND LIMITED LIABILITY
```

## 採否を分ける例

通常は署名した書類を申請者へ渡す。機関が直送を要するときは機関へ渡す。登録しない受け手にも許諾は存続し、未公開の身元を公開する義務は生じない。

## 残る負担・限界

交付手続は献呈者の手間を増やす。費用負担は依頼者に残し、登録の完了や本人確認の成功を保証しない。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。
