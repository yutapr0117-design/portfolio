# ACD 1.8 試案 §1.12 ｜ 例示を示す動詞の活用で列挙が限定的に変わる読みを防ぐ

採決前の修文案。法律家の確認は受けていない。語数差 +4 語。

[試案 L114-122](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L114-L122) ・ [試案 L142-149](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L142-L149) ・ [1.4 L622-626](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L622-L626) ・ [基準4](https://opensource.org/licenses/review-process) ・ [B3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-OSI-BOTTLENECKS.md)

## 23. 例示を示す動詞の活用で列挙が限定的に変わる読みを防ぐ —— 1.12

- 前 *""include", "including", and "in particular" are non-exhaustive."* → 後 *"Lists introduced by "include", "includes", "including", or "in particular" are non-exhaustive."*

### 読みが分かれる理由

§2.2 の includes が解釈条項の引用語形にない。単複の規則を動詞の活用にも使う余分な推論が要る。

### 境界事例

§2.2 に保存が列挙されなくても all Covered Rights から扱う。§5.4 の列挙は include を使わないため、この変更だけで例外を増やさない。

### 採否を左右する負担

他の活用形まで明示する案に比べて限定される。単なる収録を表す §10.4 の included は列挙に含めない。

作成　OpenAI Codex（ChatGPT） · AI-generated
