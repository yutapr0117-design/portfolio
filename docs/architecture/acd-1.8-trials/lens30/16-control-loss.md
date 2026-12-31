# 特許の所有終了と許諾権限だけの終了を並記する

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## 所有したことのない特許の支配を失うと Patent Claim でなくなるか

§1.7 の入口は所有又は支配だが、末文の存続句は所有をやめた者を名指す。無償で再許諾できた期間に許諾し、その後契約が終了した非所有者について、§2.5(b) が定義語に依存する場面で疑義が残る。

[ACD-1.8 試案 §1.7](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L66-L77) ・ [§2.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154) ・ [§2.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L181) ・ [§2.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L190) ・ [OSD 7・直接許諾の継続](https://opensource.org/osd)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（c2acad3ff12f）とは語列が異なる。先に上記の変更を反映した版で検討する。

空白と改行をまとめ、§1.7 の次の一箇所を置き換える。単独で 12 語から 14 語（差 +2 語）。本文は 5,169 語から 5,171 語になる。

**Before**

> A Patent Claim remains one after the Dedicator ceases to own it

**After**

> A Patent Claim remains one after the Dedicator ceases to own or control it

## 採否を分ける二例

1. 当初支配していた製造だけは、後日支配を失っても定義から消えない。既に届いた許しの存続は §2.4 と併読する。
2. 販売を一度も許諾できなかったなら、定義に残ることだけで §2.3 の販売許諾は生じない。

## 受け手への影響と残る問題

存続を明示すると非所有者の不行使の負担を広く読める。元の特許権者を新たに拘束する効力までは与えない。

**現状を残す場合**　入口の時点規則だけで十分なら、末文が所有だけを例示していることを解説し、支配の消滅と当初から権限なしを区別する。
