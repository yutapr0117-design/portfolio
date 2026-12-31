# 共有持分の待機を解く承継拘束を当該持分に限定する

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## 他の共有者が別の権利についてだけ承継人なら放棄の待機は終わるか

A のプログラムの共有者 B は、別の写真の権利だけを A から譲り受けた。§2.1 の or is bound under Section 7.2 を人単位で判定すれば、写真に関する拘束がプログラムの持分移転を防ぐ例外まで外しかねない。

[ACD-1.8 試案 §2.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L128-L139) ・ [§1.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L41) ・ [§7.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L406) ・ [§2.7](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L240) ・ [OSI 新規基準 5・共有持分](https://opensource.org/licenses/review-process)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（c2acad3ff12f）とは語列が異なる。先に上記の変更を反映した版で検討する。

空白と改行をまとめ、§2.1 の次の一箇所を置き換える。単独で 9 語から 13 語（差 +4 語）。本文は 5,169 語から 5,173 語になる。

**Before**

> to its share or is bound under Section 7.2.

**After**

> to its share or is bound under Section 7.2 as to that share.

## 採否を分ける二例

1. B が写真についてのみ拘束されるとき、放棄でプログラム持分が他者に移るとの前提なら例外を維持する。
2. 当該プログラムの B の持分自体が拘束され、残る全共有者も要件を満たすときは例外を外す。

## 受け手への影響と残る問題

放棄が延期される場合でも §2.2 は独立して働きうる。どの法域で持分移転が起きるかは決めない。

**現状を残す場合**　§7.2(a) の取得対象の限定を当然に読むなら語を増やさず、別の権利の取得で条件を満たさない旨を残す。
