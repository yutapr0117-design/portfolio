# §2.1　共有持分の放棄を保留しても独立の許諾が働くか

[§2.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L132-L135) · [§2.7](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L243-L248)　|　[OSD 7](https://opensource.org/osd)

共有者への持分移転を防ぐ例外を、同じ権利について許諾も留保する例外と読む余地を減らします。

## 採否を分ける例

共有者Aだけが適用し、Aに単独許諾権限があると仮定する。Bの適用前でも §2.2 の許諾を検討でき、Bの持分は動かないこと。

**代償と留保**　共有者全員の同意が必要な法域で権限を補えません。放棄と譲渡を同一視する法域では持分が移るリスクを別途残します。

## 英文の差分

内部検討用、未採用。法律家によるレビューは未実施。基点 `cf5664b5e4` の本文で 5,249 → 5,253 語（+4、区切り線より下の空白区切り）。他案と併用する場合は再計測する。

```sh
git apply --check docs/architecture/acd-1.8-trials/edit-options/10-coowner-stay.md
```

ACD-INK18-10 · OpenAI Codex（ChatGPT） · AI-generated

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -129,10 +129,11 @@
   2.1  Dedication. Subject to the exception that follows, the Dedicator
        irrevocably surrenders all Covered Rights, for their full terms including
        any extension, restoration or revival, and places the Work in the public
-       domain wherever such an act is given effect. A co-owner's share is
-       excepted if surrender would pass it to another co-owner, but only until
-       every other co-owner of that right has applied this Dedication to its
-       share or is bound by it under Section 7.2. Surrender transfers no rights.
+       domain wherever such an act is given effect. Only surrender of a
+       co-owner's share is deferred if it would pass that share to another
+       co-owner, and only until every other co-owner of that right has applied
+       this Dedication to its share or is bound by it under Section 7.2.
+       Surrender transfers no rights.
        The Dedicator likewise waives any Covered Right the law permits to be
        waived but not surrendered. The surrender and the waiver include any
        right, whether it arose before or after this Dedication was applied,
```
