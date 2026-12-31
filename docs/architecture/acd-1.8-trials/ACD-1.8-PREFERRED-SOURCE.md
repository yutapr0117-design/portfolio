# ACD 1.8 試案 §2.2 ｜ 複数の編集用原本があるソフトウェアのソースを許諾の例に含める

採決前の修文案。法律家の確認は受けていない。語数差 +6 語。

[試案 L142-149](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L142-L149) ・ [試案 L277-279](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L279) ・ [1.4 L226-232](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L226-L232) ・ [OSD 2](https://opensource.org/osd) ・ [B15](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-OSI-BOTTLENECKS.md)

## 11. 複数の編集用原本があるソフトウェアのソースを許諾の例に含める —— 2.2

- 前 *"including source and object code"* → 後 *"including source in each form preferred for modification, and object code"*

### 読みが分かれる理由

自動生成したコードと手で修正する入力が共存する。source の一語では、主要な編集用入力が複数あるときの配布許諾を読み落としやすい。

### 境界事例

文法と手書き実装がともに Work なら、どちらの配布も許す。配布者が生成結果しか渡さない場合の入手可能性は依然別に調べる。

### 採否を左右する負担

preferred を一つに選ぶ要求とは読ませない。§4.2 に開示義務は増えず、そもそも献呈されていない入力へは届かない。

作成　OpenAI Codex（ChatGPT） · AI-generated
