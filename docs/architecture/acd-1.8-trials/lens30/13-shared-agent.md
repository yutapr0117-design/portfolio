# 自動処理の代理先を当該行為に結び付ける

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## 一つの自動処理基盤が無関係な顧客の代理も務めるとき代理先をどこまで数えるか

同じジョブ実行機が顧客 A のために作品を変換し、顧客 B のためには別の作業をする。everyone it acts for に時点も行為も無い。A の処理に関する説明を別の顧客にも割り当てると、利用者と受益者の議論が混ざる。

[ACD-1.8 試案 §1.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L48-L51) ・ [§2.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L181) ・ [§4.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L267) ・ [§7.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L430) ・ [OSD 5・自動処理の利用者](https://opensource.org/osd)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（c2acad3ff12f）とは語列が異なる。先に上記の変更を反映した版で検討する。

空白と改行をまとめ、§1.4 の次の一箇所を置き換える。単独で 7 語から 10 語（差 +3 語）。本文は 5,169 語から 5,172 語になる。

**Before**

> its operator and everyone it acts for.

**After**

> its operator and everyone for whom it exercises that permission.

## 採否を分ける二例

1. A と共同委託者 C のための一つの変換なら、A と C の双方が当該行為の代理先。
2. B は同じ基盤を契約しただけではその行為の依頼者にならない。一方で §1.4 冒頭の You には含まれる。

## 受け手への影響と残る問題

行為の帰属を狭めても各人の直接許諾を減らさない。§7.4 の受領要件を満たすかは別の問いとして残る。

**現状を残す場合**　全員に直接許諾があるため効果の差がないとの反論は強い。字を保つなら、代理の説明から顧客一覧の開示義務を導かない例を残す。
