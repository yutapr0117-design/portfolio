# 守秘付き投稿の除外記録を誰にいつ示せばよいか

[議題205〜220の作業枝](https://github.com/yutapr0117-design/portfolio/pull/22414) の1.8試案に対する検討材料。採決・法的レビューは未実施。

[§1.11](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L97-L111) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L557-L586) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L557-L586)

## 判断が分かれる場面

守秘のあるパッチと同時に、招待された保守者全員が読める別紙で適用を留保した。公開版には別紙を載せない。published with it を一般への公表に限ると、コード内に同じ文を書いた場合と結論が分かれる。§10.4 が §10.2 用に動かす時点とは別の問題である。

## §1.11 と §10.4 の候補

§1.11 の末尾に、§10.4にも及ぶ記録の提示先を定義する案。守秘下での公表に限って代替経路を置く。

> For Sections 1.11 and 10.4, a record supplied with a confidential submission to every recipient of that submission counts as published with it.

## 対照例

同時に全受領者が読める別紙なら拾う。後日だけ掲載、担当者一人だけへの私信、提出者のPCに保存しただけの記録はこの追加文に頼れない。本文内に記した場合は従来の経路を残す。

**費用と代案**　公開されない別紙で除外が成立すると、後の利用者は§10.4の識別に依存する。採用しない場合はコード内に明記する実務例と、非公開の別紙だけでは争いが残る旨を併記する。

## 照合する字句

- 1.8 §1.11 `a record published with it, as not being a Contribution`
- 1.8 §10.4 `Contribution or a record published with it`
- 1.8 §10.4 `submitted under an obligation of confidence`

OpenAI Codex (ChatGPT) · AI-generated
