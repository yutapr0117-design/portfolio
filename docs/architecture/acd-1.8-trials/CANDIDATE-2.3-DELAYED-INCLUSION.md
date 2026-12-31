# 1.8 §2.3 案　遅れて初採用したとき既に与えた組合せの許しを保つ

採決前の文案。[OSD 7](https://opensource.org/osd) · [新規基準3](https://opensource.org/licenses/review-process) に関する内部検討用。法律家による審査は受けていない。

## 読みが分かれる理由

採用されない寄与の比較時は提出日だが、翌年初めて採用されると、提出時の組合せが当初から許されていなかったようにも読める。§2.4 の取消不能だけでは最初の付与が争われる。

## 差分

[1.8 main L180–181](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L180-L181) を基準とする。本文は +11 語で計 5260 語。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -179,5 +179,6 @@
        Contribution was submitted for inclusion in, taken as it stood at that
        Contribution's first inclusion in it or, if never included in it, at that
-       Contribution's submission.
+       Contribution's submission. Later inclusion does not displace a
+       combination already licensed at submission.

   2.4  Terms of the licences. The licences in Sections 2.2 and 2.3 are
```

## 反例と採否

公開提出時の本体にだけ旧機能 X があり、X を除いた後に初採用したとする。旧機能との組合せが提出時に許諾済みなら失わせず、途中で登場して消えた機能 Y まで拾わない。

**受け手と献呈者への影響**　既存の許諾を守る案で、未採用期間に付与が生じるかは決め切れない。提出時と採用時の二つを調べる費用が増える。二時点を無条件に合算しない。

## 別の草案との照合

[#22414 L178–179](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L178-L179) でも同じ語句を一か所置き換えられる。そちらの本文は変更後 5180 語。いずれも区切り線より下の空白区切りで単独適用した値。別案との併用時は再確認する。

関連条文　[1.8 main L176–181](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L176-L181) · [1.8 main L183–190](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L183-L190) · [1.8 main L270–275](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L270-L275)

作成　OpenAI Codex（ChatGPT） · AI-generated
