# §7.4　再譲渡した後も受益者として約束を援用できるか明らかにする

[1.8 草案 §7.4・L435–438](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L435-L438) · ACD-CUT18-38 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[OSD 7・権利の自動的な到達](https://opensource.org/osd) / [新規基準 3・適用を左右する曖昧さ](https://opensource.org/licenses/review-process)

## 読みが分かれる点

receiving を現在の所持に結び付けると、既に顧客へ渡した販売店が過去の販売に関する不行使を主張できない読みが残る。

## 提案

過去に取得したことを受益の起点とし、継続的な所持を要求しない。特許対象行為で作られた物の間接取得者も残す。

## 境界事例

A distributor resells its only copy and is sued over that sale a year later. Its past receipt still supports reliance. A stranger who never obtained either category cannot rely on this clause alone.

## 採否と受け手への影響

過去の受領者にも履行を求められる可能性が広がる。請求の時効を延長したり、すべての法域で訴権を創設したりはしない。

## 試作用差分

本文 5,249 → 5,254 語（+5）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -434,6 +434,6 @@

-  7.4  Anyone receiving Covered Material or obtaining, directly or indirectly,
-       anything made by an act described in Section 2.3 may rely on every
-       covenant and undertaking in this Dedication as an intended beneficiary,
-       to the fullest extent the law permits.
+  7.4  Anyone who has received Covered Material or obtained, directly or
+       indirectly, anything made by an act described in Section 2.3 may rely as
+       an intended beneficiary on every covenant and undertaking here to the
+       fullest extent the law permits, even after parting with it.

```
