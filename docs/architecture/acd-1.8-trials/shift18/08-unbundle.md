# 08　配布物を二つに分割してから再結合した場合の部品の地位を保つ

[OSD 8](https://opensource.org/osd) · 1.8 試案用の内部資料。採決前、法的レビューなし。

分割配信された実行モジュールを別の配布元が再結合する。梱包形態だけの変更と、組合せの相手が変わる場合を切り分ける。

### 現行の1.8草案から言えること

A separable component remains within the Work across package boundaries. Changing its partner can change the patent analysis under §2.3(a), even if repackaging alone changes nothing.

### §1.2 の変更候補

```diff
-including each separable part
+including each separable part however packaged
```

置換元は条内で空白をまとめて1件。本文 5251 語（+2、単独適用）。

### 採否を左右する反例と負担

独立のデバッグツールを同じアーカイブに入れた事実だけで Work に含めない。技術的な分離可能性の定義は残る。

### 照合先

[ACD-1.0.submission-osd.md L117-121](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission-osd.md#L117-L121) · [ACD-1.4.txt L140-141](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L140-L141)  
1.8 試案　[§1.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L36-L38) · [§2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L181) · [§2.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L183-L190)

作成　OpenAI Codex (ChatGPT) · AI-generated · ACD-SHIFT18-08
