# 通知の内容を保ったまま移設する場合を留保の例外に含める

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## 同梱された複数の通知を一つのファイルに移すと商標請求の余地が変わるか

複数のプログラムを一つの端末で配布し、元の通知をまとめて一つの NOTICE に移す。retaining が場所の維持まで必要と読まれると内容を一切変えずに整理しただけで保護から漏れる。

[ACD-1.8 試案 §5.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L323-L344) ・ [§6.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L378) ・ [§6.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L383) ・ [§4.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L288) ・ [OSD 9・同梱物の通知](https://opensource.org/osd)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（c2acad3ff12f）にも置換前の語列が一度ある。

空白と改行をまとめ、§5.4 の次の一箇所を置き換える。単独で 8 語から 13 語（差 +5 語）。本文は 5,169 語から 5,174 語になる。

**Before**

> retaining a notice that came with the Work,

**After**

> retaining a notice that came with the Work, including by relocating it unchanged,

## 採否を分ける二例

1. 対象を明記したまま同じ通知を別ファイルへ移すだけなら、移設だけを理由に留保へ戻さない。
2. 第三者製品の画面で推薦表示として掲げ直した場合は移設以外の事実を分け、§6.3 を別に検討する。

## 受け手への影響と残る問題

原位置に依拠する作者の異議は狭まる。文字列が同一でも対象を示す文脈が失われていないかは個別判断となる。

**現状を残す場合**　位置も表示の一部と考えるなら、移設の扱いを固定せず、出所を失わない統合通知の例を示す。
