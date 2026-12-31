# 1.8 §4.2 案　所属団体のない利用者にも同じ許しが届くと明示する

採決前の文案。[OSD 5](https://opensource.org/osd) · [新規基準1](https://opensource.org/licenses/review-process) に関する内部検討用。法律家による審査は受けていない。

## 読みが分かれる理由

法人格や団体名が同じでも、認定協会への加入を失った事業者だけが不利になる読みがある。identity に会員資格の変化を含むかを問わずに判断できる字を試す。

## 差分

[1.8 main L289](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L289) を基準とする。本文は +7 語で計 5256 語。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -287,5 +287,6 @@
        response that proposes different terms does not end the offer. This
        Dedication limits no permission by field of endeavour, jurisdiction,
-       purpose, scale, or any person's, group's or technology's identity.
+       purpose, scale, or membership or non-membership of any group, or any
+       person's, group's or technology's identity.

   4.3  You may distribute the Work, and any adaptation or collection containing
```

## 反例と採否

同じ事業者が同じ写しを使ったまま協会を脱退する。加入時に得た許しを退会の翌日にも行使でき、未加入の別人も同じ扱いとなる。

**受け手と献呈者への影響**　会員専用の保守サービスに加入する権利は新設しない。§5.5 の取得経路に残る人の選別はこの変更単独では解消できない。

## 別の草案との照合

[#22414 L286](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L286) でも同じ語句を一か所置き換えられる。そちらの本文は変更後 5176 語。いずれも区切り線より下の空白区切りで単独適用した値。別案との併用時は再確認する。

関連条文　[1.8 main L270–275](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L270-L275) · [#22414 L350–358](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L350-L358)

作成　OpenAI Codex（ChatGPT） · AI-generated
