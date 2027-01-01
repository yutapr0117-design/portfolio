# 04　改変したブートローダーを機器に書き込んで出荷する許しを明記する

[OSD 4](https://opensource.org/osd) · 1.8 試案用の内部資料。採決前、法的レビューなし。

ソース改変後に作る機器内バイナリに、原文書の識別子変更ルールを流用すると、別名でしか出荷できないとの誤読が生じる。

### 現行の1.8草案から言えること

The adaptation grant extends to a build from changed source. Section 10.7 confines the licence document’s naming rules to the document. Separate mark rights still matter.

### §2.2 の変更候補

```diff
-sublicense the Work and any adaptation of it.
+sublicense the Work and any adaptation of it, including builds from modified source.
```

置換元は条内で空白をまとめて1件。本文 5254 語（+5、単独適用）。

### 採否を左右する反例と負担

パッチと実行形式を別々に売る場合も許可が残る。ハードウェア全体が Work に入るとの読みや、ビルド手順の提供義務は避ける。

### 照合先

[ACD-1.0.submission-osd.md L95-99](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission-osd.md#L95-L99) · [ACD-1.4.txt L228-232](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L228-L232)  
1.8 試案　[§2.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L142-L154) · [§10.7](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L616-L619)

作成　OpenAI Codex (ChatGPT) · AI-generated · ACD-SHIFT18-04
