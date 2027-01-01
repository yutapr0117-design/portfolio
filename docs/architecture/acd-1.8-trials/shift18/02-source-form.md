# 02　編集用の字形データから作る実行用フォントで source の説明を点検する

[OSD 2](https://opensource.org/osd) · 1.8 試案用の内部資料。採決前、法的レビューなし。

編集用の輪郭とビルド済みフォントの双方を Work と指定した場合、配布形式の許しから編集用データの公開実績まで推定できるか。

### 現行の1.8草案から言えること

Section 2.2 covers distribution in source and object form. Section 4.2 imposes no source delivery duty. A release still needs evidence that developers can obtain the preferred editing form.

### §2.2 の変更候補

```diff
-including source and object code
+including source code, other preferred forms for modification, and object code
```

置換元は条内で空白をまとめて1件。本文 5255 語（+6、単独適用）。

### 採否を左右する反例と負担

選好する形式が複数でも一つに固定しない。編集用の原本が別人の管理下にあっても、配布者に原本の調達まで命じたと読ませない。

### 照合先

[ACD-1.0.submission-osd.md L62-68](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission-osd.md#L62-L68) · [ACD-1.4.txt L226-232](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L226-L232)  
1.8 試案　[§2.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L142-L154) · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L289)

作成　OpenAI Codex (ChatGPT) · AI-generated · ACD-SHIFT18-02
