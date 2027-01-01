# §1.11　投稿先の告知が誰にいつ届く必要があるか

[§1.11](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L98-L105) · [§10.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L564-L575)　|　[OSD 10・新規基準 4](https://opensource.org/osd)

告知の場所・相手・時点を何重にも挟んだ一文では、事後に表示される受領記録まで十分な告知と誤読されます。

## 採否を分ける例

同じ代理人がメールで寄与する。送付先が送信前に提示した場合と、受信後の自動返信で初めて示した場合で区別でき、クリックを求めないこと。

**代償と留保**　本人と代理人の間の授権は告知だけでは補えません。notice の定型句を固定せず、告知された内容を点検する必要が残ります。

## 英文の差分

内部検討用、未採用。法律家によるレビューは未実施。基点 `cf5664b5e4` の本文で 5,249 → 5,245 語（-4、区切り線より下の空白区切り）。他案と併用する場合は再計測する。

```sh
git apply --check docs/architecture/acd-1.8-trials/edit-options/08-notice-recipient.md
```

ACD-INK18-08 · OpenAI Codex（ChatGPT） · AI-generated

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -99,10 +99,10 @@
        behalf of a person, for inclusion in the Work of a Dedicator or in
        material offered with a notice of this Dedication, to a Dedicator,
        repository, or forum offering that Work or material to the public or to
-       those invited to contribute, with a notice, shown, where the material is
-       submitted, to the person submitting it before it is submitted, that
-       states that material submitted for inclusion is dedicated under this
-       Dedication and that this includes its patent licence. Material is
+       those invited to contribute, provided a notice is shown to the submitter
+       at the place of submission before submission occurs. It must state that
+       material submitted for inclusion is dedicated under this Dedication,
+       including its patent licence. Material is
        excluded if it is marked, when sent, in the material or a record
        published with it, as being for discussion only, or is submitted to a
        repository or forum that puts such submissions wholly under other terms
```
