# 1.8 §2.2 案　再許諾によって新たに生じる支払を基準にする

採決前の文案。[新規基準1・3](https://opensource.org/licenses/review-process) に関する内部検討用。法律家による審査は受けていない。

## 読みが分かれる理由

開発者が入手時に定額を支払った素材と、再許諾するごとに上流へ支払が発生する素材がある。前者の既払いまで計算に含めると、自由な再許諾権を取得した後も受け手に届かない。

## 差分

[1.8 main L154](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154) を基準とする。本文は +4 語で計 5253 語。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -152,5 +152,6 @@
        licence, Section 2.2 reaches only what, when Section 2.2 first reaches
        that right or at any later time, the Dedicator may grant without
-       breaching an obligation to, or incurring a payment to, another person.
+       breaching an obligation to, or incurring a payment to, another person by
+       making that grant.

   2.3  Patent licence. The Dedicator grants You a licence under the Patent
```

## 反例と採否

上流契約の再許諾権は同じとして、過去の取得代金と、今回の付与で新たに発生する支払を比較する。後者にだけ支払の限りを働かせ、他の契約違反があれば別に除く。

**受け手と献呈者への影響**　無料の再許諾を約束できる範囲が広くなる読み。受け手は上流契約を確認できないことがあり、献呈者の権原を保証する効果はない。

## 別の草案との照合

[#22414 L152](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L152) でも同じ語句を一か所置き換えられる。そちらの本文は変更後 5173 語。いずれも区切り線より下の空白区切りで単独適用した値。別案との併用時は再確認する。

関連条文　[1.8 main L137–140](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L137-L140) · [1.8 main L183–190](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L183-L190)

作成　OpenAI Codex（ChatGPT） · AI-generated
