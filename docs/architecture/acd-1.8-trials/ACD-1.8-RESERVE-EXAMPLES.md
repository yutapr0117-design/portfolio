# ACD 1.8 試案 §1.10 ｜ 留保の例示を定義と信号の解釈規則で二重管理しない

採決前の修文案。法律家の確認は受けていない。語数差 -5 語。

[試案 L91-96](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L91-L96) ・ [試案 L252-256](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L252-L256) ・ [1.4 L130-136](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L130-L136) ・ [基準4](https://opensource.org/licenses/review-process) ・ [B3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-OSI-BOTTLENECKS.md)

## 22. 留保の例示を定義と信号の解釈規則で二重管理しない —— 1.10

- 前 *""Reservation" means any measure (including acts, notices, metadata, protocol elements, signals and contractual terms) whereby a rightsholder purports to withhold, or opt out of, permission"* → 後 *""Reservation" means any measure, including a contractual term, by which a rightsholder purports to withhold or opt out of permission"*

### 読みが分かれる理由

§3.1 はヘッダー等まで列挙するが §1.10 は別のリストを使う。両方にない媒体だけが漏れるという読みを減らす。

### 境界事例

新しいデータ形式で保存された留保は信号名を問わず機能で判定する。単なる生成日時は許可を留保するものではない。

### 採否を左右する負担

物理的な行為や表示も含むことの強調を失う。§3.1 に出ない契約条項は例として定義に残す。

作成　OpenAI Codex（ChatGPT） · AI-generated
