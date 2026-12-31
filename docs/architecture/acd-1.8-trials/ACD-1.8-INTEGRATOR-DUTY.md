# ACD 1.8 試案 §10.4 ｜ 除外素材を後から外した新版で識別を続ける範囲を版ごとに限る

採決前の修文案。法律家の確認は受けていない。語数差 +3 語。

[試案 L580-592](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L580-L592) ・ [試案 L270-275](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L270-L275) ・ [1.4 L168-182](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L168-L182) ・ [基準6](https://opensource.org/licenses/review-process) ・ [B1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-OSI-BOTTLENECKS.md)

## 34. 除外素材を後から外した新版で識別を続ける範囲を版ごとに限る —— 10.4

- 前 *"in a form that accompanies the Work, so that a person or an automated system"* → 後 *"in a form accompanying each version that includes that material, so that a person or an automated system"*

### 読みが分かれる理由

will identify の対象に履歴上の全素材まで含めると、識別の負担が除去後も累積する。反対に最新版だけの一覧は旧配布物の欠落を隠す。

### 境界事例

v1 にだけ第三者ファイルがあれば v1 には記す。完全に除去した v2 には求めない。v2 がそのファイルを履歴ごと同梱すれば再度含有を調べる。

### 採否を左右する負担

同一素材を複数版に収録した者の版別の手間が明らかになる。version がない連続配信については別の言い方も検討する。

作成　OpenAI Codex（ChatGPT） · AI-generated
