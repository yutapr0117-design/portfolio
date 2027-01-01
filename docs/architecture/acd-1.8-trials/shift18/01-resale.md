# 01　有償の複製を無償で再配布した場合に配布一回ごとの債務が生じるか

[OSD 1](https://opensource.org/osd) · 1.8 試案用の内部資料。採決前、法的レビューなし。

売り手が提供した最初のコピーと、買い手が自分で作った再配布分では、費用の根拠が異なる。1.4 の説明を引き継ぐ際に、再配布回数に連動する支払いまで例外に含める危険がある。

### 現行の1.8草案から言えること

A Dedicator can charge for delivering its copy. A charge for permission to redistribute falls outside §5.4(c), even if the invoice calls it delivery.

### §5.4 の変更候補

```diff
-a copy that the Dedicator provides
+a copy the Dedicator supplies (excluding fees for permission to redistribute it)
```

置換元は条内で空白をまとめて1件。本文 5255 語（+6、単独適用）。

### 採否を左右する反例と負担

発注先が在庫を一括購入し、後で数量を精算する契約は残す。実費の発送代行まで排除する読みが残るなら現行を維持する。

### 照合先

[ACD-1.0.submission-osd.md L50-61](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission-osd.md#L50-L61) · [ACD-1.0.submission.md L208](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission.md#L208)  
1.8 試案　[§5.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L328-L347) · [§5.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L304-L308) · [§2.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L183-L190)

作成　OpenAI Codex (ChatGPT) · AI-generated · ACD-SHIFT18-01
