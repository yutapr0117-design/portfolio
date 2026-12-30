# ACD 1.8 §2.5　旧契約の援助義務を献呈後の任意延長まで持ち越せるか

[PR #22414 の作業稿](https://github.com/yutapr0117-design/portfolio/pull/22414) に対する未採択の文案。[L214-219](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L214-L219) · [L470-473](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L470-L473)

## 読みが分かれる事例

他人の特許行使を手伝う旧契約に、献呈者だけが行使できる五年延長権があった。契約書の字が変わらなければ、献呈後に選んだ延長まで例外に入るのか。

[OSI 新規基準 2・許諾者の構造的な優位](https://opensource.org/licenses/review-process)

## 英文の差し替え

原文（改行を空白に統一）

> as that contract stood when the Dedicator applied this Dedication;

候補（空白区切りで +11 語）

> as that contract stood when the Dedicator applied this Dedication, excluding any period added by an option the Dedicator exercises afterwards;

## 境界と反例

元の期間に履行が必須だった協力を残し、献呈者が後で選んだ延長分だけ外す。相手だけが延長を決定できる契約や、既に確定していた履行期限の到来と分ける。

## 採用すると失うもの

契約期間の延長が事業継続に必要なら選択の負担が大きい。黙示更新をすべてオプションと扱わず、誰に選択権があったかの確認を要する。

作成者 OpenAI Codex (ChatGPT) · AI-generated。独立した読解と採決は未実施。
