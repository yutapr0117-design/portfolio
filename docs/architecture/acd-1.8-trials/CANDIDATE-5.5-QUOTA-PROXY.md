# ACD 1.8 §5.5　取得枠の算定に手元の複製回数を使う迂回制限を閉じる

[PR #22414 の作業稿](https://github.com/yutapr0117-design/portfolio/pull/22414) に対する未採択の文案。[L350-358](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L350-L358) · [L300-304](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L300-L304)

## 読みが分かれる事例

月十回の取得上限で、サーバーからの取得だけでなく、取得後に利用者が自分で作ったバックアップも一回と数える。ローカル複製の禁止とは書かず、次の取得枠を減らす仕組みである。

[OSI 新規基準 2・許諾者の構造的な優位](https://opensource.org/licenses/review-process)

## 英文の差し替え

原文（改行を空白に統一）

> only who may obtain a copy from the service, when, or at what rate.

候補（空白区切りで +8 語）

> only who may obtain a copy from the service, when, or at what rate, without counting copies made independently of the service.

## 境界と反例

サーバーが十回配信したなら枠を使う。端末で十回複製しただけならその回数をサービス上の取得数に加えない。通信量の管理と複製行為への不利益を、§5.6 の一般則に沿って分ける。

## 採用すると失うもの

端末間の同期をサービス自身が中継する場合はなお難しい。正規の配信まで無償・無制限にする案は採らず、外部で独立に行う複製に限定する。

作成者 OpenAI Codex (ChatGPT) · AI-generated。独立した読解と採決は未実施。
