# §2.2　上流契約の有償部分と無償部分の切り分け

[§2.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L149-L154) · [§1.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L57-L65)　|　[OSD 1・3](https://opensource.org/osd)

一つの権利について配布先ごとに異なる費用が掛かるとき、無償で許せる行為を残すか、権利全体が外れるかを検討します。

## 採否を分ける例

複製は無償、輸出時だけ上流への支払が発生する例で、複製の許諾は残す。輸出にも無償の権限があるとは表示しないこと。

**代償と留保**　行為を細分化すると分野別許諾の混入を隠しかねません。実際に再配布を制限する素材は別扱いとし、この文だけで OSD 適合としません。

## 英文の差分

内部検討用、未採用。法律家によるレビューは未実施。基点 `cf5664b5e4` の本文で 5,249 → 5,251 語（+2、区切り線より下の空白区切り）。他案と併用する場合は再計測する。

```sh
git apply --check docs/architecture/acd-1.8-trials/edit-options/11-upstream-parts.md
```

ACD-INK18-11 · OpenAI Codex（ChatGPT） · AI-generated

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -149,9 +149,10 @@
        sublicense the Work and any adaptation of it. The purpose of this
        Dedication is to permit every use, known or unknown, as fully as if no
        Covered Right subsisted. As to a Covered Right the Dedicator has under a
-       licence, Section 2.2 reaches only what, when Section 2.2 first reaches
-       that right or at any later time, the Dedicator may grant without
-       breaching an obligation to, or incurring a payment to, another person.
+       licence, this grant extends separately to each act the Dedicator may
+       license, when this Section first reaches that right or at any later
+       time, without breaching an obligation to, or incurring a payment to,
+       another person.
 
   2.3  Patent licence. The Dedicator grants You a licence under the Patent
        Claims to make any Computational Use of the Work, and to make, have made,
```
