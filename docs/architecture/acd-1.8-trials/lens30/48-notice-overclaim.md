# 適用通知の権利留保の説明を献呈者と本文の範囲に揃える

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## 短い適用通知だけで未保有の権利や無関係な特許も全て処分したように見えるか

通知例の No rights in this work are reserved は、直後の商標等の但し書きを読んでも、同じ素材に別の人が持つ権利や §2.3 で届かない請求項まで利用できると誤解されうる。

[ACD-1.8 試案 §10.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L499-L517) ・ [§1.6](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L57) ・ [§2.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154) ・ [§6.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L370) ・ [OSI 新規基準 4・通知の正確性](https://opensource.org/licenses/review-process)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（c2acad3ff12f）にも置換前の語列が一度ある。

空白と改行をまとめ、§10.1 の次の一箇所を置き換える。単独で 7 語から 12 語（差 +5 語）。本文は 5,169 語から 5,174 語になる。

**Before**

> No rights in this work are reserved.

**After**

> The Dedicator gives up or licenses rights only within this Dedication's scope.

## 採否を分ける二例

1. 第三者のコードを含む配布物で、通知例だけから第三者の許諾を取得済みとは断定できない。
2. 献呈者が全権利を持つ単独作品では、要約の変更により §2.1 の放棄も §2.2 の許諾も縮めない。

## 受け手への影響と残る問題

簡潔で強い意思表明を弱める代償がある。権利放棄の意図は本文で明示し、所有の保証を新設しない。

**現状を残す場合**　現状を維持する場合、通知例の直近に権利者ごとの対象範囲を示す実例を付ける。
