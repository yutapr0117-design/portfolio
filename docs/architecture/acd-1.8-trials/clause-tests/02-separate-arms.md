# 派生物と計算利用の両方になる行為で特許の二経路を独立させる

ACD 1.8 の未採用案 · [§2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L181) · [§1.8](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L79-L83) · [§1.9](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L85-L89) · [§1.13](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L124-L125) · [新規基準 5](https://opensource.org/licenses/review-process)

**問題**　同じ行為が (a) と (b) の両方に分類できるとき、用途に特化した (b) を優先して (a) を使えないと読む余地を検討する。

**既存の選択肢**　[UPL-1.0 L5-11](https://github.com/spdx/license-list-data/blob/cc4fe1ac462bd3ad3c81a07234baf7d9541ee871/text/UPL-1.0.txt#L5-L11)　列挙された Larger Works と未改変のソフトウェアを別に扱う。列挙方式で足りる案件と、二つの根拠が重なる案件を分けて検討できる。

## 2. T2 —— 2.3 の試案

- 前 *"on any theory:"* → 後 *"on any theory, if either or both of the following tests are met:"*

## 読み分け

- 派生版による自動処理で、文書どおりの組合せにある Work の機能が侵害原因だとする。学習由来を立証できなくても (a) の根拠は残す。
- Work を含まない重み単体が処理の結果だというだけなら、(a) の派生関係も (b) の特徴の由来も補えない。

**判断と代償**　選言の明記を支持する。ただし寄与限定段落が制限するのは (a) だけである。組合せの制限を (b) にも広げる政策変更は別に審査する。

起案　OpenAI Codex（ChatGPT） · AI生成。法律家による審査前。
