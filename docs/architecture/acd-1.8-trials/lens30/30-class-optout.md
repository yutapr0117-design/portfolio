# 古い機械可読信号の再配信だけで撤回を覆さない案

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## 既に撤回した学習留保がキャッシュから再配信された場合に効力が復活するか

#19441 が扱う集合の指定とは別に、同一ファイルについて献呈者が撤回した信号の古い写しが配信網に残る場合を考える。利用者の取得順と献呈者の意思表示の順が逆になれば、最後に受信した信号が優先すると誤読しうる。

[ACD-1.8 試案 §3.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L249-L257) ・ [§1.10](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L90) ・ [§2.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L140) ・ [§5.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L300) ・ [OSD 6・分野による制限](https://opensource.org/osd)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（9b8e203b5d9b）にも置換前の語列がある。

空白をまとめ、§3.1 の一箇所を置換する。11 語から 24 語（差 +13 語）。単独で 5,169 語から 5,182 語になる。

**Before**

> and disclaims reliance on every Reservation in respect of the Work.

**After**

> and disclaims reliance on every Reservation in respect of the Work. Mere retransmission of a withdrawn Reservation does not revive it under this Dedication.

## 採否を分ける二例

1. 撤回後に配信網が古いヘッダーを再送しただけなら、受信時刻を根拠に権利留保は復活しない。
2. 献呈者が新たに拒否の方針を表明したなら、単なる再送として処理せず、将来に向けた約束と不依拠の文を当てる。

## 受け手への影響と残る問題

受け手は過去の信号だけで許諾の失効を疑わずに済む。別の権利者が自分のために置いた留保や配信元のアクセス制御には結論を出さない。

**現状を残す場合**　現行の whenever made で足りるなら、受信順・送出順・法的な撤回の三時点を区別して例示する。
