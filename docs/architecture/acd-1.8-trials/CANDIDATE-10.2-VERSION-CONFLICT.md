# 1.8 §10.2 案　競合する版表記を掲載順だけで決めない

採決前の文案。[新規基準3・8](https://opensource.org/licenses/review-process) に関する内部検討用。法律家による審査は受けていない。

## 読みが分かれる理由

一枚の通知の上部は 1.6 と明記し、末尾の機械可読な欄だけが 1.8 を示す。表示順を入れ替えるだけで適用版まで変わると、自動整形で付与範囲が揺れる。

## 差分

[1.8 main L558](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L558) を基準とする。本文は +15 語で計 5264 語。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -556,5 +556,6 @@
        terms puts nothing under other terms. In Section 10.2, a notice placed
        with a Dedicator's authority is placed by that Dedicator. Section 10.1
-       identifiers match regardless of case.
+       identifiers match regardless of case. Neither of two conflicting version
+       designations in one notice takes priority by its position alone.

   10.3 Anyone holding or potentially holding rights of their own in material may
```

## 反例と採否

同じ衝突を持つ通知の二行を入れ替えて比べる。意図的に両版を選択肢とした通知は衝突と同視せず、相反する場合は位置以外に指定の根拠を求める。

**受け手と献呈者への影響**　版を自動選択する規則は加えない。表示順を唯一の根拠にした受け手には不利になり得る。既に明確な通知で成立した許諾は保つ。

## 別の草案との照合

[#22414 L551](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L551) でも同じ語句を一か所置き換えられる。そちらの本文は変更後 5184 語。いずれも区切り線より下の空白区切りで単独適用した値。別案との併用時は再確認する。

関連条文　[1.8 main L507–510](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L507-L510) · [1.8 main L529–537](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L529-L537)

作成　OpenAI Codex（ChatGPT） · AI-generated
