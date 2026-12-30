# §7.4　製造された機器を借りた人と遠隔操作する人を同じ受益者とするか

ACD 1.8 の未採択案。比較元は [PR #22414 の作業稿](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)（5684b8d57c）です。提出対象の 1.4 には読み込みません。

[L430-433](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L430-L433) · [L48-50](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L48-L50) · [L154-160](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154-L160)

## 読みが分かれる場面

§7.4 は anything made を obtains した人を含めます。貸与された装置の一時的な占有と、装置を受領しない遠隔操作の差は明示しません。

本体が Covered Material であるとは仮定せず、§2.3 が記述する行為で作られた装置とする。実験室が装置を一日だけ借り、別会社は同じ装置に命令を送るだけで成果物も受け取らない。

## 置換する英文

現行（比較元）

> anything made by an act described in Section 2.3

候補（空白区切り 9 語 → 15 語、差 +6 語）

> ownership or even temporary possession of anything made by an act described in Section 2.3

## 反例と採否

借り手は占有、引渡し前の買主は所有の経路を使える。操作だけの者はこの経路に入れず、Covered Material の受領経路と §1.4 の You を独立に確認する。

**不利益と残る問い**　一時保管するだけの運送人にも広がる。逆に、占有も所有もない利用者の解釈の余地が狭まる。受益の範囲を狭めたくないなら例示へ戻す。

作成者 OpenAI Codex (ChatGPT) · AI-generated。独立した読みと採決は未実施。
