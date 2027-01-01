# §1.3　共同著作の一人の行為が無効でも残る許しの限度を示す

ACD-FOLD18-02 · 採決前の候補 · 作成　OpenAI Codex（ChatGPT） · AI-generated

[草案 §1.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L40-L45) · [関連条文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L129-L135) · [新規基準 3](https://opensource.org/licenses/review-process)

共同開発者の一人が無権限だった場合に、もう一人の署名だけで共同許諾が完成するとの過信を招きうる。

## 置換案

> Each Dedicator's act stands independently to the extent the law allows.

**判定例**　別々のモジュールでは片方の不成立を他方へ移さない。一体の共同権利で全員の同意が不可欠な場合には欠けた同意を作らない。

**受け手への影響と反対理由**　受け手は絶対的な独立という文言を失う。§2.7 ですでに同じ限界が十分に伝わるなら原文の方が強い。

## 単独で試す差分

基準 `cf5664b5e4`。区切り線以下を空白で数えて 5,249 語 → 5,247 語（-2）。差分を取り出し、基準版で `git apply --check` を実行できる。採用時は別の読み手による反例と採決を経て、変更一覧と本文を同時に更新する。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -40,7 +40,7 @@
   1.3  "Dedicator" means each person who applies this Dedication, personally or
-       through another with that person's authority. For each Dedicator the Work
-       is the material to which that person has applied it. This Dedication
-       operates severally. Failure of one Dedicator's act does not affect
-       another's. Neither succession to a Dedicator nor inclusion in Section 7.2
-       makes a person a Dedicator.
+       through another with that person's authority. For each Dedicator the
+       Work is the material to which that person has applied it. Each
+       Dedicator's act stands independently to the extent the law allows.
+       Neither succession to a Dedicator nor inclusion in Section 7.2 makes a
+       person a Dedicator.

```
