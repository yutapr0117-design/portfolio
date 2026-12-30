# 代理適用の部分的な授権を権利別に扱う案を示す

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## 代理人の権限が著作権に限られる場合に本人の特許まで付くか

従業員はコードの著作権を許諾できるが、会社の特許を許諾できない。§1.3 は人ごとの分離を明記する一方、一人の本人に属する権利のうち一部だけを扱う権限で ACD 全体を適用できるかは明示しない。

[ACD-1.8 試案 §1.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L41-L47) ・ [§1.6](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L57) ・ [§2.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154) ・ [§10.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L518) ・ [OSI 新規基準 5・適用の全形態](https://opensource.org/licenses/review-process)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（c2acad3ff12f）にも置換前の語列が一度ある。

空白と改行をまとめ、§1.3 の次の一箇所を置き換える。単独で 9 語から 26 語（差 +17 語）。本文は 5,169 語から 5,186 語になる。

**Before**

> Failure of one Dedicator's act does not affect another's.

**After**

> Failure of one Dedicator's act does not affect another's. An agent's lack of authority over one right does not itself defeat an authorised act concerning another.

## 採否を分ける二例

1. 会社が ACD による著作権の処分だけを有効に授権したと仮定する。特許の授権欠缺だけで前者まで失わせない。
2. 配布だけ許された販売店による ACD 表示には、著作権の献呈権限さえ推定しない。

## 受け手への影響と残る問題

受け手が著作権の許しを残せる反面、外観が同じでも特許を伴わない危険がある。部分適用を自由に選べる例外として悪用されるなら採らない。

**現状を残す場合**　全体の適用権限を要すると読む場合、会社の包括的な授権を確認できないコピーに依拠する代償を開示する。
