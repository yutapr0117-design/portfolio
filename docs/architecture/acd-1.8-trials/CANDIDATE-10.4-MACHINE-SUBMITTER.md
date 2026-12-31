# 1.8 §10.4 案　送信を認めた人と単に送信作業を担った人を区別する

採決前の文案。[新規基準1・2](https://opensource.org/licenses/review-process) に関する内部検討用。法律家による審査は受けていない。

## 読みが分かれる理由

§1.11 の通知を示す相手と、誰の権利を実際に出すかは別問題になる。the submitter's own included が機械の運用を代行した会社まで常に献呈者とするかが曖昧である。

## 差分

[1.8 main L564–565](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L564-L565) を基準とする。本文は +4 語で計 5253 語。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -562,6 +562,7 @@
        authors of this Dedication.

-  10.4 Each person on whose authority, the submitter's own included, a
-       Contribution is submitted applies this Dedication to it, other than to
+  10.4 Each person on whose authority a Contribution is submitted, including a
+       submitter acting on their own authority, applies this Dedication to it,
+       other than to
        material that the person only passed on with another person's notice of
        this Dedication, and becomes a Dedicator as to it, unless that person, or
```

## 反例と採否

取引先の決めた変更を送るだけの運用会社と、自社の保有する変更も自らの判断で送る運用会社を比べる。後者が自分の資格でも献呈する余地を保つ。

**受け手と献呈者への影響**　受け手は送信担当者の権利が一律に得られるという読みを失う。本人の承認がどこまで必要かを別途判断する負担があり、代理権の立証方法は増やさない。

## 別の草案との照合

[#22414 L557–558](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L557-L558) でも同じ語句を一か所置き換えられる。そちらの本文は変更後 5173 語。いずれも区切り線より下の空白区切りで単独適用した値。別案との併用時は再確認する。

関連条文　[1.8 main L40–45](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L40-L45) · [#22414 L101–105](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L101-L105)

作成　OpenAI Codex（ChatGPT） · AI-generated
