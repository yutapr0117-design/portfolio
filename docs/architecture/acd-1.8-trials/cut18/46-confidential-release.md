# §10.2　秘密保持下の提供と一般公開による適用を別の経路にする

[1.8 草案 §10.2・L526–537](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L526-L537) · ACD-CUT18-46 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[新規基準 3・適用を左右する曖昧さ](https://opensource.org/licenses/review-process) / [新規基準 6・履行可能性](https://opensource.org/licenses/review-process)

## 読みが分かれる点

依頼人のために受領する者と秘密保持義務を負う者の二つの除外が、公衆への公開と同じ長文にあり、どの受領に掛かるのか追いづらい。

## 提案

公開または独立した非秘密の受領と、寄与の経路を分ける。通知による署名と全文の効力は独立して維持する。

## 境界事例

A principal sends a build only to its escrow agent with a notice. That event alone fails the ordinary route. A later public release with the notice can qualify. A confidential Contribution has its own timing rule.

## 採否と受け手への影響

守秘の有無は取引事実に依存する。代理人が適用する側と受け取る側の両方にいるとき、誰のための受領かを個別に判断する。

## 試作用差分

本文 5,249 → 5,229 語（-20）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -525,14 +525,14 @@

-  10.2 A person applies this Dedication to material only when that person, or
-       another with that person's authority, makes the material available, with
-       such a notice, to the public or to someone who receives it neither on
-       that person's behalf nor under an obligation of confidence, or when it is
-       submitted as a Contribution under Section 10.4. Such a notice, placed by
-       a Dedicator, is sufficient notice of this Dedication, whose terms apply
-       in full even without an accompanying copy of this text. The Dedicator
-       adopts such a notice as the Dedicator's signature, to the fullest extent
-       the law permits. Neither passing on or recording another person's notice
-       with the material it applies to, nor mentioning this Dedication, applies
-       it to anything unless done in a way that a reasonable recipient would
-       understand as applying it. Leaving in place a notice received with
+  10.2 A person applies this Dedication only by making material available
+       personally or through an authorised representative with a Section 10.1
+       notice, or through a Contribution under Section 10.4. The first route
+       requires availability to the public or to a recipient who neither
+       receives it on that person's behalf nor owes confidentiality as to the
+       material. The Dedicator's notice suffices for the full terms to apply
+       even without a copy of this text. The Dedicator adopts the notice as a
+       signature to the fullest extent permitted by law. Forwarding or
+       recording another person's notice with the relevant material or
+       mentioning this Dedication applies it only if a reasonable recipient
+       would understand the act as applying it. Leaving in place a notice
+       received with
        material, even when adding material of one's own beside it, is not by
```
