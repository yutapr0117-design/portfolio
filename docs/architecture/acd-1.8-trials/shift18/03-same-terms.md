# 03　原版を保持したまま差分にも同一条件を選べることを配布条項で示す

[OSD 3](https://opensource.org/osd) · 1.8 試案用の内部資料。採決前、法的レビューなし。

第三者の差分と自作の差分が混じる移植版で、同じ条件を選べることを理由に他人の権利まで献呈したと読ませない。

### 現行の1.8草案から言えること

Section 4.3 permits distribution on the original terms. A port author can apply the text to their own rights under §10.3. Another contributor’s part needs its own basis.

### §4.3 の変更候補

```diff
-including terms incompatible with this Dedication
+including these terms or terms incompatible with them
```

置換元は条内で空白をまとめて1件。本文 5251 語（+2、単独適用）。

### 採否を左右する反例と負担

同じ条件で配る選択と、自分が献呈者になる意思表示を分ける。選択肢の追記だけで旧来の通知を再掲した人を拘束するなら採らない。

### 照合先

[ACD-1.0.submission.md L205](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission.md#L205) · [ACD-1.0.submission-osd.md L86-94](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission-osd.md#L86-L94)  
1.8 試案　[§4.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L291-L295) · [§10.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L560-L562) · [§1.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L40-L45)

作成　OpenAI Codex (ChatGPT) · AI-generated · ACD-SHIFT18-03
