# §1.10　権利留保の目的と伝達手段を切り分ける

[1.8 草案 §1.10・L91–96](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L91-L96) · ACD-CUT18-08 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[OSD 10・技術中立性](https://opensource.org/osd) / [新規基準 3・適用を左右する曖昧さ](https://opensource.org/licenses/review-process)

## 読みが分かれる点

新しい通信方式の登場で、権利者による機械学習の拒否が特定のヘッダーに限られるか、単なる技術信号でも該当するかが問題になる。

## 提案

何を拒む表示かを定義の中心に置き、機械可読な信号と契約を同格の例にする。§3.1 が効く範囲を別に判断できる。

## 境界事例

A contractual opt-out and a protocol flag conveying the same refusal both qualify. A checksum that conveys no refusal does not. A third party's rights require a separate inquiry.

## 採否と受け手への影響

acts の例示を削ると黙示の行為を落とすおそれがあるため、行為を含む表現を保持する。EU 法上の留保の有効性は判定しない。

## 試作用差分

本文 5,249 → 5,244 語（-5）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -90,8 +90,7 @@

-  1.10 "Reservation" means any measure (including acts, notices, metadata,
-       protocol elements, signals and contractual terms) whereby a rightsholder
-       purports to withhold, or opt out of, permission for text and data mining
-       or for the development of a machine learning model. Reservations include
-       those under Article 4(3) of Directive (EU) 2019/790 or laws of similar
-       effect.
+  1.10 A "Reservation" is any act or measure by which a rightsholder purports
+       to withhold or opt out of permission for text and data mining or machine
+       learning model development. Examples include notices, metadata, protocol
+       signals, contractual terms and reservations under Article 4(3) of
+       Directive (EU) 2019/790 or similar laws.

```
