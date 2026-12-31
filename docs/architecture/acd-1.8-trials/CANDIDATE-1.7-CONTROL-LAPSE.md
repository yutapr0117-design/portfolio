# §1.7　一度も所有せず許諾権限だけを失った請求項は残るか

ACD 1.8 の未採択案。比較元は [PR #22414 の作業稿](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)（5684b8d57c）です。提出対象の 1.4 には読み込みません。

[L66-76](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L66-L76) · [L154-160](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154-L160) · [L181-188](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L181-L188) · [L208-219](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L208-L219)

## 読みが分かれる場面

§1.7 の入口は所有と支配の両方ですが、出口は own だけです。所有せず支配していた請求項が定義から外れると、§2.4 の既存許諾と §2.5(b) の約束が違う日に消える読みが生じます。

大学が他人の特許につき、無償で再許諾する権限だけを三年間持つ。二年目に適用し、四年目に請求項の行使権も失ったとする。冒頭の時点指定からは既に残るとも読めるが、後段が所有だけを再掲している。

## 置換する英文

現行（比較元）

> A Patent Claim remains one after the Dedicator ceases to own it,

候補（空白区切り 12 語 → 14 語、差 +2 語）

> A Patent Claim remains one after the Dedicator ceases to own or control it,

## 反例と採否

権限が失効した後も定義上は残す。もともと一度も所有も支配もせず、後願の規定にも当たらない請求項は増やさない。§2.3 の行為別の支配は別途確認する。

**不利益と残る問い**　権限を失った後でも献呈者に不行使の負担が残る。元の所有者が拘束される保証や、与えられなかった行為の許諾には使えない。

作成者 OpenAI Codex (ChatGPT) · AI-generated。独立した読みと採決は未実施。
