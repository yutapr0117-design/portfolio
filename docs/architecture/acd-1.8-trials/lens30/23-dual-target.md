# 寄与の特許範囲を提出先ごとに独立して判定する

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## 同じ修正を二つの上流に別々に送ったとき組合せの基準が混ざるか

一つの修正を互換実装 X と Y に独立して送る。X は採用し Y は保留する。§2.3(a) 末段の first inclusion を差分の内容だけで決めると、先に採用された X の状態が Y の組合せの基準になりうる。

[ACD-1.8 試案 §2.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154-L180) ・ [§1.11](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L97) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L557) ・ [§1.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L41) ・ [OSD 8・製品からの独立](https://opensource.org/osd)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（c2acad3ff12f）にも置換前の語列が一度ある。

空白と改行をまとめ、§2.3 の次の一箇所を置き換える。単独で 11 語から 17 語（差 +6 語）。本文は 5,169 語から 5,175 語になる。

**Before**

> that Contribution was submitted for inclusion in, taken as it stood

**After**

> that Contribution was submitted for inclusion in, assessed separately for each target and taken as it stood

## 採否を分ける二例

1. X については X への初回統合時点での X を使い、Y の追加機能を混ぜない。
2. Y が未採用のままなら Y への提出時点の Y を使う。両方を含む第三の製品までは自動的に指定しない。

## 受け手への影響と残る問題

Y 側で別個の組合せを数えると寄与者の特許負担は増えうる。一般の §2.3(b) への変更はない。

**現状を残す場合**　§1.11 で既に二つの Contribution と読めるなら、共通のコミット ID だけで基準時を一つにしない例を示す。
