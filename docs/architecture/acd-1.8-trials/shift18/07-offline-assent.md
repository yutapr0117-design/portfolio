# 07　受領者の代わりに起動する配備サービスの行為を承諾に数える範囲を絞る

[OSD 7](https://opensource.org/osd) · 1.8 試案用の内部資料。採決前、法的レビューなし。

受領者が触る前にホスティング会社が自動実行する。1.4 の無承諾という説明を写すと、法が承諾を求める場面の申込みと、誰が承諾できるかが消える。

### 現行の1.8草案から言えること

The direct grant needs no prior act under §2.4. Where law requires acceptance, §4.2 keeps an offer open and allows conduct to accept it. Authority matters when a host acts for someone else.

### §4.2 の変更候補

```diff
-An act this Dedication permits may accept the offer.
+Anyone may accept by a permitted act, personally or through an authorised agent.
```

置換元は条内で空白をまとめて1件。本文 5253 語（+4、単独適用）。

### 採否を左右する反例と負担

他人の無権限な実行で本人が承諾したことにしない。代理以外の法定代理や機械による権利行使を不当に狭めるなら採らない。

### 照合先

[ACD-1.0.submission.md L209](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission.md#L209) · [ACD-1.4.txt L149-152](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L149-L152)  
1.8 試案　[§4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L289) · [§2.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L183-L190) · [§1.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L47-L49)

作成　OpenAI Codex (ChatGPT) · AI-generated · ACD-SHIFT18-07
