# 提出と同時に相手へ届く非公開の討議指定を認める

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## 非公開のレビュー画面にだけ書いた discussion only は公表要件を満たすか

招待制のコードレビューで差分そのものは実装候補として送り、ヘッダに評価限定と明記した。§1.11 は素材外の記録を published with it とする。投稿先にだけ見える同時送付の明示的な留保が排除されると、後日統合された時に想定外の献呈になりうる。

[ACD-1.8 試案 §1.11](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L97-L112) ・ [§10.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L518) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L557) ・ [§4.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L267) ・ [OSI 新規基準 6・投稿時の実行可能性](https://opensource.org/licenses/review-process)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（c2acad3ff12f）にも置換前の語列が一度ある。

空白と改行をまとめ、§1.11 の次の一箇所を置き換える。単独で 14 語から 17 語（差 +3 語）。本文は 5,169 語から 5,172 語になる。

**Before**

> in the material or a record published with it, as being for discussion only

**After**

> in the material or a record delivered with it to the recipient, as being for discussion only

## 採否を分ける二例

1. 受領者へ同時送付された公開前の記録に討議限定があれば、その送付に適用する。
2. 送信者の手元のメモや、相手が既に受け取った後の書き足しは同時送付に当たらない。

## 受け手への影響と残る問題

受け手には公開画面だけで権利を判断できない負担が増す。§10.4 の除外表示と担当者が記録を引き継げることを採否の条件にする。

**現状を残す場合**　公表の要件を維持するなら、非公開で渡す場合には差分自体への明記が確実であることを送信前に案内する。
