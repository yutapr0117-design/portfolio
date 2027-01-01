# §2.3(a)　組合せを想定した設計が Work の設計か抽出機能の設計かを定める

[1.8 草案 §2.3(a)（L164–167）](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L164-L167) · [OSD 8](https://opensource.org/osd)

with which it の先行詞は Work と subject matter のどちらにも見える。単体で再利用される機能の想定環境が製品全体より広いと結論が変わる。

## 改稿候補

組合せの相手を測る設計と説明の対象を Work と明記し、侵害原因となる主題との役割を分ける。

対象の句（改行と連続する空白は一つの空白として照合）

> material with which it is designed, documented,

置換案

> material with which the Work is designed, documented,

## 読みが変わる境界

- 画像変換機能が別製品にも使えるだけでは、元の Work がその機器を想定したことにはならない。
- Work の説明書がその機器を明示する場合は、単体部品の説明書になくても文書化の経路を調べる。

## 採用した場合の代償

受け手は一般用途の部品単独の予想だけを援用する余地を失う。部品自体を別途献呈した場合には、その部品が Work になる。

---

ACD-VERB31-88 · OpenAI Codex（ChatGPT、AI生成） · 未採決・法的審査なし。

基準版 cf5664b5e4 の区切り線より下で一意に置換。単独適用で +1 語（5,249 → 5,250 語）。草案への反映と変更一覧の更新は採決後。
