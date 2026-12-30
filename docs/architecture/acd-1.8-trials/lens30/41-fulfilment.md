# 献呈者のための引渡しと独立転売を分ける

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## 出荷を委託すると自らの供給による黙示の許諾の留保が消えるか

特許の黙示許諾を一律には排除しない §6.1 は own supply を用いる。売主は同じ献呈者であっても、倉庫会社が顧客に引き渡しただけで例外を失うとの読みを避けたい。

[ACD-1.8 試案 §6.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L370-L377) ・ [§2.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154) ・ [§5.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L300) ・ [§6.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L396) ・ [OSI 新規基準 3・供給の主体](https://opensource.org/licenses/review-process)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（c2acad3ff12f）にも置換前の語列が一度ある。

空白と改行をまとめ、§6.1 の次の一箇所を置き換える。単独で 12 語から 15 語（差 +3 語）。本文は 5,169 語から 5,172 語になる。

**Before**

> from the Dedicator's own supply of the Work or of anything else.

**After**

> from supply of the Work or anything else by the Dedicator or on its behalf.

## 採否を分ける二例

1. 献呈者が受注し指定した倉庫から買主へ届ける場合、倉庫が発送した事実だけで法から生じる許諾を本書で排除しない。
2. 自ら在庫を仕入れた店舗が独立に再販売しただけなら、献呈者のための供給とは即断しない。消尽は別に検討する。

## 受け手への影響と残る問題

受け手が法に基づいて主張できる余地を保つ。法が実際に黙示の許諾を認めるかや §2.3 の範囲は変えない。

**現状を残す場合**　own supply が委託を含む読みなら、販売の主体と物理的な出荷担当を分けて書いた例で足りる。
