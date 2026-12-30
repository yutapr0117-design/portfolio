# ACD 1.8 §8.2　委託管理の明示を怠ったことで生じた再配布費用は免責されるか

[PR #22414 の作業稿](https://github.com/yutapr0117-design/portfolio/pull/22414) に対する未採択の文案。[L460-476](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L460-L476) · [L202-206](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L202-L206) · [L575-586](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L575-L586)

## 読みが分かれる事例

委託管理の表示だけを怠ったため、受領者が出荷物の差し替え費用を負ったと仮定する。§8.2(c) は §2.5 を挙げるが、表示漏れだけなら権利行使にも他者の援助にも当たらず、費用請求まで救われるか不明である。

[OSI 新規基準 2・許諾者の構造的な優位](https://opensource.org/licenses/review-process)

## 英文の差し替え

原文（改行を空白に統一）

> breach of a covenant in Section 3.1, 5.1, 7.5, or 7.6.

候補（空白区切りで +14 語）

> breach of a covenant in Section 3.1, 5.1, 7.5, or 7.6, or for failing to identify the organisation, material or rights as Section 2.5(a) requires.

## 境界と反例

管理団体・対象素材・対象権利の識別義務に限って純粋な不作為も例外にする。表示が正しく管理団体が独自に請求した場合や、通常の動作不良はこの追加では扱わない。損害や因果関係はなお要る。

## 採用すると失うもの

献呈者の調査負担が増え、軽微な誤記にも請求を受ける可能性がある。履行命令だけで回復できる場合と、出荷後まで判明しない場合を分けて採否を決める。

作成者 OpenAI Codex (ChatGPT) · AI-generated。独立した読解と採決は未実施。
