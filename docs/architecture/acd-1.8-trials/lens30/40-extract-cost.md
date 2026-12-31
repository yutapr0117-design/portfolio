# 作品の抽出に必要な一時複製に不行使を及ぼす候補を置く

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## 独立素材を一時的に展開しなければ作品を取り出せないときの不行使はどこまでか

辞書全体を一度展開しなければ同梱されたソースを復元できない圧縮形式を想定する。§5.6 は取り出しへの異議を抑えるが、展開時の一時複製に独立の請求が向けられると実行可能性が変わる。

[ACD-1.8 試案 §5.6](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L355-L369) ・ [§2.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L140) ・ [§5.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L306) ・ [§6.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L370) ・ [OSI 新規基準 6・抽出時の技術的必要性](https://opensource.org/licenses/review-process)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（c2acad3ff12f）にも置換前の語列が一度ある。

空白と改行をまとめ、§5.6 の次の一箇所を置き換える。単独で 8 語から 17 語（差 +9 語）。本文は 5,169 語から 5,178 語になる。

**Before**

> against extracting or re-utilising what is the Work.

**After**

> against extracting or re-utilising what is the Work or making temporary copies strictly necessary to extract it.

## 採否を分ける二例

1. 取り出すために避けられない作業用の一時コピーであれば、献呈者の別素材に関する権利の不行使に含める。
2. 取り出した後で辞書全体を検索用に保存する利用や、第三者素材への許諾は含めない。

## 受け手への影響と残る問題

献呈者は必要な中間複製について請求できる範囲を失う。別の抽出方式が実用的かで必要性の評価は変わる。

**現状を残す場合**　extracting に不可避な工程も入ると解するなら、独立素材が別の権利者に属する事例の開示を残す。
