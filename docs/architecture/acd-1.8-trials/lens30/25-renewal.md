# 管理団体の徴収例外を委託の残存部分ごとに限定する

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## 管理委託から一部の権利を戻した後も全体が例外に残るか

契約更新そのものを扱った #22521 と異なり、契約期間中に当初からの返還条項で一部の権利だけが戻る例を検討する。複製と公衆送信を一括委託した後、複製だけが戻った場合、契約全体の存続を根拠に両方とも引き揚げ不要と説明できてしまう。

[ACD-1.8 試案 §2.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L190-L230) ・ [§1.6](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L57) ・ [§2.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L140) ・ [§7.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L401) ・ [OSD 1・管理団体に対する約束](https://opensource.org/osd)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（9b8e203b5d9b）にも置換前の語列がある。

空白をまとめ、§2.5 の一箇所を置換する。6 語から 13 語（差 +7 語）。単独で 5,169 語から 5,176 語になる。

**Before**

> while that assignment or entrustment continues

**After**

> to the extent and for as long as that assignment or entrustment continues

## 採否を分ける二例

1. 複製権が委託から外れた後は、残った送信権を理由に複製まで例外に入れない。
2. 同じ管理団体が当初の条件で扱い続ける送信権には引き続き例外を検討する。

## 受け手への影響と残る問題

受け手には残存範囲が明確になる。献呈者は権利ごとに確認する負担を負う。過去の料金の消滅や管理団体への直接の拘束を意味しない。

**現状を残す場合**　a right と it の対応だけで十分と読むなら、権利返還の日を挟む二時点で例外の範囲を開示する。
