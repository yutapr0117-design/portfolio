# 通信の混雑制御だけを示す信号を留保の定義から外す

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## 再試行までの秒数を返す応答は学習権限の留保か

一時的な混雑で返す Retry-After を自動索引器が機械学習の恒久的拒否と読む場面。§1.10 は信号を含み、§3.1 が将来の留保まで禁じるので、通信制御と権利行使を分ける判断点が必要になる。

[ACD-1.8 試案 §1.10](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L90-L96) ・ [§3.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L249) ・ [§5.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L345) ・ [§5.6](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L355) ・ [OSD 10・プロトコル中立性](https://opensource.org/osd)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（c2acad3ff12f）にも置換前の語列が一度ある。

空白と改行をまとめ、§1.10 の次の一箇所を置き換える。単独で 6 語から 16 語（差 +10 語）。本文は 5,169 語から 5,179 語になる。

**Before**

> Reservations include those under Article 4(3)

**After**

> A signal governing only transmission timing is not a Reservation. Reservations include those under Article 4(3)

## 採否を分ける二例

1. 再試行まで60秒という時刻の指示だけなら、それを根拠に学習許諾が取り消されたとは読まない。
2. 同じ応答に時刻と学習禁止の主張が併記された場合、後者まで例外にしない。別の権利者の宣言も献呈者に帰属させない。

## 受け手への影響と残る問題

受け手は過負荷対策の解除まで求められない。技術上の制御に見せた恒久的な拒否には only の限界が残る。

**現状を残す場合**　現行の purports to withhold が既に目的を絞っている。維持する場合は許諾の状態と取得の再試行を別々に記録する例を示す。
