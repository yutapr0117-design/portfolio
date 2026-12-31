# 献呈者のために受託者が運転するサービスを §5.5 で区別する

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## 遠隔実行の委託先が替わると同じサービス規約への例外は消えるか

#22843 が扱う再使用できるキャッシュと異なり、受け手に写しが一切渡らない同じサービスを考える。献呈者の自社設備から受託事業者の設備に切り替えた場合に、契約相手も操作内容も同じまま §5.5(b) の例外だけが失われるか。

[ACD-1.8 試案 §5.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L345-L354) ・ [§4.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L288) ・ [§5.6](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L355) ・ [§2.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L140) ・ [OSD 8・取得後の独立利用](https://opensource.org/osd)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（9b8e203b5d9b）にも置換前の語列がある。

空白をまとめ、§5.5 の一箇所を置換する。11 語から 20 語（差 +9 語）。単独で 5,169 語から 5,178 語になる。

**Before**

> a service through which the Dedicator runs the Work for others,

**After**

> a service through which the Dedicator, itself or through an operator acting on its behalf, runs the Work for others,

## 採否を分ける二例

1. 運用だけ外注し、献呈者の指図に従ってそのために処理するなら、献呈者によるサービスの提供と同じ範囲で例外を検討する。
2. 受託者が無関係の製品として独自に販売する処理や、受け手に渡った写しへの制約をこの句だけで例外に含めない。

## 受け手への影響と残る問題

委託経由のサービス制限を受け手が争う余地は小さくなりうる。単に同じソフトを使う業者にまで例外が拡張されないことと §5.6 の保護を確認する。

**現状を残す場合**　通常の runs で外注も含むと読む場合、設備の所有者と処理を指示する者を分けて説明する。
