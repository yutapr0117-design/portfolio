# 1.8 §6.3 案　既存通知の保持と付け足した推薦表示を区別する

採決前の文案。[OSD 4](https://opensource.org/osd) · [新規基準3](https://opensource.org/licenses/review-process) に関する内部検討用。法律家による審査は受けていない。

## 読みが分かれる理由

alone は省略には付くが保持には付かない。元の通知をそのまま表示した枠内で、別の文を足して献呈者の推薦を装った場合まで除外されるとの主張を残す。

## 差分

[1.8 main L389](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L389) を基準とする。本文は +1 語で計 5250 語。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -387,5 +387,6 @@
   6.3  Sections 2.5(c), 2.5(d), and 2.6 do not reach a false representation that
        the Dedicator authored, endorsed, approved, sponsored or is associated
-       with a work. Omitting attribution alone, or retaining a notice that
+       with a work. Omitting attribution alone, or merely retaining a notice
+       that
        accompanied or was contained in the Work, is no false statement or
        representation here.
```

## 反例と採否

同じ通知を一字も動かさず、その隣に虚偽の『この製品を推薦』を加える。保持そのものは引き続き自由で、追加した虚偽の表示を別に評価する。

**受け手と献呈者への影響**　単なる配置替えで責任を生む意図はない。虚偽の要件や請求の根拠は他の法に委ねる。出所を示すだけの利用を狭めない。

## 別の草案との照合

[#22414 L385](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L385) でも同じ語句を一か所置き換えられる。そちらの本文は変更後 5170 語。いずれも区切り線より下の空白区切りで単独適用した値。別案との併用時は再確認する。

関連条文　[1.8 main L382–385](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L382-L385) · [1.8 main L338–339](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L338-L339)

作成　OpenAI Codex（ChatGPT） · AI-generated
