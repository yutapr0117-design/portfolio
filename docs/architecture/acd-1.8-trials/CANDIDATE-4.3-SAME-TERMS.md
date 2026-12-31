# 1.8 §4.3 案　同一条件での改変版の再配布を明示する

採決前の文案。[OSD 3](https://opensource.org/osd) · [新規基準5](https://opensource.org/licenses/review-process) に関する内部検討用。法律家による審査は受けていない。

## 読みが分かれる理由

独自条件での配布が目立つ一方で、新たな権利を持つ改変者が同じ版を自分の追加分にも使えることを確認するには §10.3 まで読む必要がある。

## 差分

[1.8 main L291](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L291) を基準とする。本文は +8 語で計 5257 語。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -289,5 +289,6 @@
        purpose, scale, or any person's, group's or technology's identity.

-  4.3  You may distribute the Work, and any adaptation or collection containing
+  4.3  You may distribute adaptations on these same terms. You may distribute
+       the Work, and any adaptation or collection containing
        it, on any terms You choose, including terms incompatible with this
        Dedication. Those terms govern what You give and do not narrow what the
```

## 反例と採否

追加分に権利を持つ人が同じ ACD を選ぶ場合と、別条件を選ぶ場合の双方を残す。元の通知を保持しただけで追加分も自動で献呈されたとは扱わない。

**受け手と献呈者への影響**　同条件の選択を強制しない。新しい一文も末尾の §5 の制約に従う。第三者素材の再許諾は保証しない。

## 別の草案との照合

[#22414 L288](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L288) でも同じ語句を一か所置き換えられる。そちらの本文は変更後 5177 語。いずれも区切り線より下の空白区切りで単独適用した値。別案との併用時は再確認する。

関連条文　[1.8 main L534–539](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L534-L539) · [1.8 main L560–562](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L560-L562)

作成　OpenAI Codex（ChatGPT） · AI-generated
