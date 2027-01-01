# §1.3　同じ人が別々に行う二度の適用の独立性

[§1.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L42-L45) · [§10.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L526-L531)　|　[新規基準 1・3](https://opensource.org/licenses/review-process)

現状は二人の献呈者を対比しており、同じ人の先行行為に瑕疵があるときの後行行為への波及が読みにくくなっています。

## 採否を分ける例

代理権のない提出の後に本人が同じ素材を適式に公開する。後の適用が自立し、最初の時点に遡るとは読めないこと。

**代償と留保**　一件の適用を権利ごとに細分化する根拠にはしません。最初の瑕疵が両行為に共通なら両方が失敗し得ます。

## 英文の差分

内部検討用、未採用。法律家によるレビューは未実施。基点 `cf5664b5e4` の本文で 5,249 → 5,249 語（+0、区切り線より下の空白区切り）。他案と併用する場合は再計測する。

```sh
git apply --check docs/architecture/acd-1.8-trials/edit-options/02-several-acts.md
```

ACD-INK18-02 · OpenAI Codex（ChatGPT） · AI-generated

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -39,9 +39,9 @@
 
   1.3  "Dedicator" means each person who applies this Dedication, personally or
        through another with that person's authority. For each Dedicator the Work
-       is the material to which that person has applied it. This Dedication
-       operates severally. Failure of one Dedicator's act does not affect
-       another's. Neither succession to a Dedicator nor inclusion in Section 7.2
+       is the material to which that person has applied it. Each application
+       stands alone. Failure of one application leaves every other application
+       intact. Neither succession to a Dedicator nor inclusion in Section 7.2
        makes a person a Dedicator.
 
   1.4  "You" means every person or automated system, whether or not exercising a
```
