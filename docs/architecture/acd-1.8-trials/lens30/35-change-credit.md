# 版番号や改変表示の要望も拘束しないことを明示する

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## 作者が改変版への版番号変更を強く求めたとき配布前提になるか

原作者が CHANGELOG に「改変版は別番号を付けること」と書く。§4.4 が例示するのは帰属と引用で、虚偽表示を残す §6.3 と重ねると版番号の据え置きだけでも配布を止められると誤読されうる。

[ACD-1.8 試案 §4.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L293-L299) ・ [§4.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L288) ・ [§6.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L383) ・ [§5.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L323) ・ [OSD 4・改変元の表示](https://opensource.org/osd)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（c2acad3ff12f）にも置換前の語列が一度ある。

空白と改行をまとめ、§4.4 の次の一箇所を置き換える。単独で 5 語から 10 語（差 +5 語）。本文は 5,169 語から 5,174 語になる。

**Before**

> including for attribution or citation,

**After**

> including for attribution, citation, change notices or distinct version numbers,

## 採否を分ける二例

1. 番号をそのままにして改変ソースと再ビルド品を配る行為に、要望だけから追加条件を作らない。
2. 元作者が当該ビルドを承認したと偽る行為は別に §6.3 で検討する。

## 受け手への影響と残る問題

再配布側の負担を明確に減らす一方で、原作者のサポート先を混乱させる可能性は残る。商標も許諾しない。

**現状を残す場合**　§4.2 で既に変更点の表示は不要なので、版番号と虚偽の承認の差だけを解説する選択もある。
