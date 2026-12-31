# 混合請求のうち許された利用に依拠する部分を切り分ける

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## 一つの請求に作品の利用と独立の契約違反が混在すると不行使は全体に及ぶか

作品の再利用そのものを違法とする主張と、同時に行った別の業務で顧客の秘密を漏らした主張が一つの請求にまとまる。§2.5(d) の any other claim を丸ごと扱うと、請求のまとめ方が結果を左右する。

[ACD-1.8 試案 §2.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L190-L230) ・ [§5.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L323) ・ [§6.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L383) ・ [§6.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L389) ・ [OSI 新規基準 3・請求原因の分離](https://opensource.org/licenses/review-process)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（c2acad3ff12f）にも置換前の語列が一度ある。

空白と改行をまとめ、§2.5 の次の一箇所を置き換える。単独で 9 語から 13 語（差 +4 語）。本文は 5,169 語から 5,173 語になる。

**Before**

> any other claim, known or unknown, treating a use

**After**

> any other claim, known or unknown, to the extent it treats a use

## 採否を分ける二例

1. 公開済み作品を再利用したという理由だけの部分には不行使を適用する。見出しを契約違反に替えただけでは避けられない。
2. 作品に含まれない顧客名簿を別業務で漏らした部分は、再利用の主張と併合されただけでは守られない。

## 受け手への影響と残る問題

一括して請求を退けられるとの期待は減るが、独立の違法行為を守る誤読も抑える。分割できない損害の配分は未解決。

**現状を残す場合**　既存の by reason of が同じ限定を担うなら、§5.4(a) の一部請求との違いを説明する。
