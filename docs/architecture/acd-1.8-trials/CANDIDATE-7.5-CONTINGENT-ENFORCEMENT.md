# 1.8 §7.5 案　担保設定時の約束を将来の行使条件から切り離す

採決前の文案。[新規基準2・6](https://opensource.org/licenses/review-process) に関する内部検討用。法律家による審査は受けていない。

## 読みが分かれる理由

§7.2(b) の取得者が拘束される時と、§7.5 で献呈者が移転条件を決める時は違う。担保権者がまだ行使できないことを理由に、設定契約で献呈を外せると読む余地がある。

## 差分

[1.8 main L446](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L446) を基準とする。本文は +8 語で計 5257 語。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -444,5 +444,6 @@
        application on which a claim Section 2.5(b) would reach may be granted,
        or, to the extent that Section 5.6 limits it, a right in material that
-       Section 5.6 describes, only subject to this Dedication.
+       Section 5.6 describes, only subject to this Dedication, even where
+       enforcement depends on a later event.

   7.6  The Dedicator covenants to sign, on request and at the requester's
```

## 反例と採否

返済が続く間は権利を行使できない担保契約を締結する。設定時から献呈に従わせる約束を確認し、債務不履行が生じた時に誰が拘束されるかは §7.2(b) で別に判定する。

**受け手と献呈者への影響**　受け手は契約の空白を避けられる。献呈者には将来の条件を契約時に扱う負担がある。担保権の執行時期や優先順位までは動かさない。

## 別の草案との照合

[#22414 L441](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L441) でも同じ語句を一か所置き換えられる。そちらの本文は変更後 5177 語。いずれも区切り線より下の空白区切りで単独適用した値。別案との併用時は再確認する。

関連条文　[1.8 main L416–420](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L416-L420) · [1.8 main L440–446](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L440-L446)

作成　OpenAI Codex（ChatGPT） · AI-generated
