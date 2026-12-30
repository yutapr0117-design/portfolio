# ACD 1.8 §5.4　再配布すると返らない預り金を複製代金から外す

[PR #22414 の作業稿](https://github.com/yutapr0117-design/portfolio/pull/22414) に対する未採択の文案。[L337-339](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L337-L339) · [L300-304](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L300-L304)

## 読みが分かれる事例

媒体を返せば戻る保証金と、第三者にコピーを渡したら没収される保証金が同じ領収書にある。支払時にはどちらも媒体に対する金銭に見える。

[OSI 新規基準 2・許諾者の構造的な優位](https://opensource.org/licenses/review-process)

## 英文の差し替え

原文（改行を空白に統一）

> to use the Work; or

候補（空白区切りで +14 語）

> to use the Work. A sum forfeited for exercising a permission here does not fall within this exception; or

## 境界と反例

媒体紛失による実費精算と、許された再配布だけを理由にした没収を分ける。後者は例外の外へ戻し §5.1 を適用する。受領者に新たな返金手続は課さない。

## 採用すると失うもの

返却期限後に複製物を持ち続けた場合、媒体保有と利用許諾の争いが重なる。現物の所有を与える文としては使えず、違約金一般の有効性も決められない。

作成者 OpenAI Codex (ChatGPT) · AI-generated。独立した読解と採決は未実施。
