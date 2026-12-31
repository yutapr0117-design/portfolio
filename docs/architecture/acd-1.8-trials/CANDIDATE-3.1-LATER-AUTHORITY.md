# 1.8 §3.1 案　留保を置いた時点と撤回権限の取得時点を分ける

採決前の文案。[新規基準1・3・7](https://opensource.org/licenses/review-process) に関する内部検討用。法律家による審査は受けていない。

## 読みが分かれる理由

whenever made は留保を置く時点に掛かる。献呈時に撤回権限がなく、後に取得する場合、撤回が一回限りの行為か継続するのかが分かれ得る。

## 差分

[1.8 main L258–259](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L258-L259) を基準とする。本文は +6 語で計 5255 語。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -257,5 +257,6 @@
        respect of the Work that the Dedicator has the power to withdraw
        otherwise than solely as another person's representative, whenever made,
-       and disclaims reliance on every Reservation in respect of the Work.
+       as soon as that power exists, and disclaims reliance on every Reservation
+       in respect of the Work.

   3.2  The Dedicator makes no representation that any right subsists in any part
```

## 反例と採否

初日に第三者だけが撤回でき、翌月に献呈者が自分の資格で撤回権限を取得する。翌月からの撤回と、初日からの不援用を分けて扱う。代理権しかないときは除外を残す。

**受け手と献呈者への影響**　取得前の第三者の意思を消さない。別途の撤回手続を要する法域で手続が完了すると保証しない。献呈者に後日の権限確認の負担が残る。

## 別の草案との照合

[#22414 L255–256](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L255-L256) でも同じ語句を一か所置き換えられる。そちらの本文は変更後 5175 語。いずれも区切り線より下の空白区切りで単独適用した値。別案との併用時は再確認する。

関連条文　[1.8 main L91–96](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L91-L96) · [1.8 main L252–259](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L252-L259)

作成　OpenAI Codex（ChatGPT） · AI-generated
