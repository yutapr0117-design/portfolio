# 1.8 §10.2 案　適用通知とファイル内の文字列の例を区別する

採決前の文案。[OSD 10](https://opensource.org/osd) · [新規基準6](https://opensource.org/licenses/review-process) に関する内部検討用。法律家による審査は受けていない。

## 読みが分かれる理由

版を識別できる触読の添付票を媒体と一緒に渡しても、ファイル内のコメントやマーカーの例しか目立たないとテキスト埋込みが必須に見える。

## 差分

[1.8 main L527–528](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L527-L528) を基準とする。本文は +3 語で計 5252 語。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -526,5 +526,6 @@
   10.2 A person applies this Dedication to material only when that person, or
        another with that person's authority, makes the material available, with
-       such a notice, to the public or to someone who receives it neither on
+       such a notice in any medium, to the public or to someone who receives it
+       neither on
        that person's behalf nor under an obligation of confidence, or when it is
        submitted as a Contribution under Section 10.4. Such a notice, placed by
```

## 反例と採否

同じ版と同じ対象を明記した触読の添付票とプレーンテキストを比べる。媒体だけでは優劣を付けず、版を欠く表示はどの形式でもこの句では補わない。

**受け手と献呈者への影響**　§1.11 の事前告知は別の要件。通知が実際に添えられたかの立証と、外部法上の署名形式は残る。

## 別の草案との照合

[#22414 L519–520](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L519-L520) でも同じ語句を一か所置き換えられる。そちらの本文は変更後 5172 語。いずれも区切り線より下の空白区切りで単独適用した値。別案との併用時は再確認する。

関連条文　[1.8 main L507–510](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L507-L510) · [1.8 main L539–544](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L539-L544)

作成　OpenAI Codex（ChatGPT） · AI-generated
