# ACD 1.8 試案 §3.2 ｜ 人が選別した自動生成部分にも権利主張をしない範囲を揃える

採決前の修文案。法律家の確認は受けていない。語数差 +1 語。

[試案 L261-266](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L261-L266) ・ [試案 L456-462](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L456-L462) ・ [1.4 L117-119](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L117-L119) ・ [1.4 L451-461](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L451-L461) ・ [基準3](https://opensource.org/licenses/review-process) ・ [B15](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-OSI-BOTTLENECKS.md)

## 25. 人が選別した自動生成部分にも権利主張をしない範囲を揃える —— 3.2

- 前 *"regardless of human direction, review or editing,"* → 後 *"regardless of human direction, selection, review or editing,"*

### 読みが分かれる理由

1.4 は selected と書いた。1.8 の review が、多数の生成案から人が一つを選ぶ操作まで含むかで断言の範囲が動く。

### 境界事例

千個の自動生成関数から一個選んでも関数そのものに関する宣言を維持する。人が書き下ろした結合コードまで自動生成扱いにしない。

### 採否を左右する負担

選択・配列自体に成立し得る別個の権利まで否認したと見える危険がある。自動生成された部分という限定を維持する。

作成　OpenAI Codex（ChatGPT） · AI-generated
