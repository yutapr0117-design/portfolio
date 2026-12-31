# ACD 1.8 試案 §1.2 ｜ 切り出した部品を別製品へ組み込んでも Work の範囲に残す

採決前の修文案。法律家の確認は受けていない。語数差 +8 語。

[試案 L36-38](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L36-L38) ・ [試案 L291-295](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L291-L295) ・ [1.4 L79-82](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L79-L82) ・ [1.4 L140-141](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L140-L141) ・ [OSD 8](https://opensource.org/osd) ・ [基準1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-OSI-BOTTLENECKS.md)

## 17. 切り出した部品を別製品へ組み込んでも Work の範囲に残す —— 1.2

- 前 *"including each separable part but excluding"* → 後 *"including each separable part even when distributed separately or in another product, but excluding"*

### 読みが分かれる理由

separable は切り離す前の性質だけを表し得る。切り出し後の配布と再統合に効力をつなげたい。

### 境界事例

ツール群から一つの実装を取り出して配布し、別の製品へ組み込む。元の実装を維持し、新製品の残りを Work に取り込まない。

### 採否を左右する負担

何が切り離せるかはなお事実問題。§2.3(a) の組合せによる特許の範囲まで固定する趣旨ではない。

作成　OpenAI Codex（ChatGPT） · AI-generated
