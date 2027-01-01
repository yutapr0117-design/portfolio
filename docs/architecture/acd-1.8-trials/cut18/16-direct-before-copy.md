# §2.4　複製取得前の行為にも直接許諾が届くことを先に示す

[1.8 草案 §2.4・L183–190](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L183-L190) · ACD-CUT18-16 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[OSD 7・権利の自動的な到達](https://opensource.org/osd) / [新規基準 7・既存ライセンスとの差](https://opensource.org/licenses/review-process)

## 読みが分かれる点

複製を受け取らず製造の申出をする人が、中間者の許諾を先に得る必要があると誤読しやすい。

## 提案

許諾者、全員への直接性、開始時点を冒頭に置く。非行使による失効の否定と譲渡・再許諾可能性を維持する。

[MIT-0](https://opensource.org/license/mit-0) との比較　MIT-0 は複製を得る人への許諾という表現を用いる。ここでは複製入手に先立つ直接性に比較を絞り、黙示の権利を否定しない。

## 境界事例

A dealer offers a covered product before delivery. Receipt is not the trigger. The dealer still has to bring the act and claim within §2.3 and consider §4.2 where acceptance matters.

## 採否と受け手への影響

適用後に初めて取得された権利の発生前まで遡るという読みを避けるため、許諾が届く範囲を §2.2 と §2.3 に残す。

## 試作用差分

本文 5,249 → 5,228 語（-21）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -182,10 +182,9 @@

-  2.4  Terms of the licences. The licences in Sections 2.2 and 2.3 are
-       worldwide, royalty-free, non-exclusive, sublicensable, and transferable.
-       They are irrevocable for the full term of each Covered Right and Patent
-       Claim they reach, including any extension, restoration or revival of that
-       right or claim. None of these licences lapses because it is not
-       exercised. Each person holds these licences directly from the Dedicator,
-       whoever supplied Covered Material, from when the Dedicator applies this
-       Dedication, even without that person's prior receipt or action.
+  2.4  Terms of the licences. From application, each person holds the Section
+       2.2 and 2.3 licences directly from the Dedicator, regardless of supplier
+       and without prior receipt or action. Both licences are worldwide,
+       royalty-free, non-exclusive, sublicensable and transferable. Each is
+       irrevocable for the full term of every right or claim it reaches,
+       including extensions, restorations and revivals. Non-use does not end
+       either licence.

```
