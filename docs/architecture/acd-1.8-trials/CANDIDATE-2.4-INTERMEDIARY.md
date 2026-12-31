# 1.8 §2.4 案　仲介者の再許諾権に依存しない直接取得を示す

採決前の文案。[OSD 7](https://opensource.org/osd) · [新規基準3](https://opensource.org/licenses/review-process) に関する内部検討用。法律家による審査は受けていない。

## 読みが分かれる理由

代理販売店が自分の許諾を有効に渡せなかったとき、受領者がその販売店の地位を引き継ぐことと、献呈者から独立に取得することを混同しやすい。

## 差分

[1.8 main L189](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L189) を基準とする。本文は +5 語で計 5254 語。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -187,5 +187,6 @@
        right or claim. None of these licences lapses because it is not
        exercised. Each person holds these licences directly from the Dedicator,
-       whoever supplied Covered Material, from when the Dedicator applies this
+       regardless of the supplier or its authority to sublicense, from when the
+       Dedicator applies this
        Dedication, even without that person's prior receipt or action.

```

## 反例と採否

有効に公開された同じ Work を、再許諾権を持つ仲介者と、許諾を取り次ぐ権限を欠く仲介者から入手する。受領者の §2.4 の根拠はどちらでも献呈者自身にある。

**受け手と献呈者への影響**　献呈者本人に権利がなかった事案を救えない。仲介者の行為の適法性は別途残る。

## 別の草案との照合

[#22414 L186–187](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L186-L187) でも同じ語句を一か所置き換えられる。そちらの本文は変更後 5174 語。いずれも区切り線より下の空白区切りで単独適用した値。別案との併用時は再確認する。

関連条文　[1.8 main L151–154](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L151-L154) · [1.8 main L378–380](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L378-L380)

作成　OpenAI Codex（ChatGPT） · AI-generated
