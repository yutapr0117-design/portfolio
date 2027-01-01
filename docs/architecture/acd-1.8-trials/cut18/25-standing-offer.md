# §4.2　承諾を必要とする法域でも対案の提示で申込みを消さない

[1.8 草案 §4.2・L277–289](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L289) · ACD-CUT18-25 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[OSD 7・権利の自動的な到達](https://opensource.org/osd) / [OSD 5・人・集団](https://opensource.org/osd) / [OSD 6・利用分野](https://opensource.org/osd) / [OSD 10・技術中立性](https://opensource.org/osd)

## 読みが分かれる点

一般の無条件性と、法が承諾を要求する場合だけの申込みが一段落に入り、価格の対案を送った人が再び受諾できるのか追いにくい。

## 提案

手続不要の原則、法が要求する場合の予備的な申込み、差別のない対象という三つの文脈に分ける。

## 境界事例

A distributor asks for paid support, gets no reply, then exercises a permission. A counterproposal does not exhaust the offer. A separate support deal still needs its own basis.

## 採否と受け手への影響

行為による承諾が必ず成立するとは言わない。申込みの存続と承継人を拘束できるかは法律の限界を受ける。

## 試作用差分

本文 5,249 → 5,216 語（-33）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -276,15 +276,16 @@

-  4.2  In particular, You need not know of or accept this Dedication, give
-       attribution, reproduce notices, state changes, disclose source, license
-       anything on any terms, or inform anyone of anything. So far as the law
-       requires acceptance for any licence, consent, waiver or covenant here to
-       arise or bind, this Dedication is an irrevocable offer to everyone. The
-       Dedicator waives notice of acceptance. An act this Dedication permits may
-       accept the offer. The offer also binds and is made on behalf of everyone
-       Section 7.2 names. It survives any transfer or the Dedicator's death or
-       dissolution, and can be accepted for the full term of each right it
-       concerns, including a right on which rests a claim it concerns. A
-       response that proposes different terms does not end the offer. This
-       Dedication limits no permission by field of endeavour, jurisdiction,
-       purpose, scale, or any person's, group's or technology's identity.
+  4.2  You need not know of or accept this Dedication, give attribution,
+       reproduce notices, state changes, disclose source, license anything on
+       any terms or notify anyone.
+
+       Where law requires acceptance for a licence, consent, waiver or covenant
+       to arise or bind, this Dedication is an irrevocable offer to everyone. A
+       permitted act may accept it. The Dedicator waives notice of acceptance.
+       The offer binds and is made on behalf of all persons in Section 7.2. It
+       survives transfer, death, dissolution and counterproposals and remains
+       open for each relevant right's full term, including rights underlying
+       relevant claims.
+
+       No permission here varies by field of endeavour, jurisdiction, purpose,
+       scale or the identity of a person, group or technology.

```
