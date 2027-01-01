# 10　紙の部品表に書いた除外箇所を機械だけでも読める必要があるかを決める

[OSD 10](https://opensource.org/osd) · 1.8 試案用の内部資料。採決前、法的レビューなし。

印刷された部品表では人は除外箇所を特定できるが自動読取は難しい。or を両方必須と読むと紙で寄与を含める献呈者だけに追加作業が生じる。

### 現行の1.8草案から言えること

Section 10.4 puts identification on the including Dedicator. The word “or” leaves a review question about human-readable material. Ordinary recipients have no format-conversion duty.

### §10.4 の変更候補

```diff
-so that a person or an automated system can determine what this Dedication does not cover
+so that people, automated systems or both can identify what this Dedication excludes
```

置換元は条内で空白をまとめて1件。本文 5246 語（-3、単独適用）。

### 採否を左右する反例と負担

紙だけでも足りる反面、特定の機械しか読めない形式が通り得る。送信側が指定した専用サービスだけで判別できる事例を採否の基準にする。

### 照合先

[ACD-1.0.submission-osd.md L143-147](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission-osd.md#L143-L147) · [ACD-1.4.txt L171-177](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L171-L177)  
1.8 試案　[§10.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L564-L592) · [§2.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L192-L231) · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L289)

作成　OpenAI Codex (ChatGPT) · AI-generated · ACD-SHIFT18-10
