# ACD 1.8 §10.2　条件付き寄託からの初回引渡しで誰の権限を見るか

[PR #22414 の作業稿](https://github.com/yutapr0117-design/portfolio/pull/22414) に対する未採択の文案。[L518-525](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L518-L525) · [L557-574](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L557-L574)

## 読みが分かれる事例

供給元が保守を終了した場合だけソースを出せる寄託先に、表示付きソースを預けた。寄託時には秘密を負い、後日の引渡しには供給元が立ち会わない。

[OSI 新規基準 5・適用の全パターン](https://opensource.org/licenses/review-process)

## 英文の差し替え

原文（改行を空白に統一）

> with that person's authority, makes the material available, with such a notice,

候補（空白区切りで +11 語）

> with that person's authority, including authority to release it on an event that has occurred, makes the material available, with such a notice,

## 境界と反例

保守終了後、授権がなお有効で、秘密を負わない顧客に表示付きで出した時点を見られる。誤検知による早期引渡しには同じ授権は使えない。寄託時点に遡らせない。

## 採用すると失うもの

供給元の消滅後も代理権が存続するとは書けない。受領者は停止要件の事実を知りにくく、条件付き授権を通常の利用条件と誤解させる危険もある。

作成者 OpenAI Codex (ChatGPT) · AI-generated。独立した読解と採決は未実施。
