# ACD 1.8 §10.4　秘密寄与のうち一つの修正だけが公開されたときの発効単位

[PR #22414 の作業稿](https://github.com/yutapr0117-design/portfolio/pull/22414) に対する未採択の文案。[L569-574](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L569-L574) · [L174-179](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L174-L179)

## 読みが分かれる事例

一本の非公開パッチで修正Aと未公開の製品機能Bを渡し、保守者はAだけを公開する。it が寄与全体ならAまで待機し、一部分で足りるならBまで公開扱いになるおそれがある。

[OSI 新規基準 3・結果を変える曖昧さ](https://opensource.org/licenses/review-process)

## 英文の差し替え

原文（改行を空白に統一）

> with it included, as that Section states;

候補（空白区切りで +12 語）

> with the relevant part of that Contribution included, as that Section states, and then only as to that part;

## 境界と反例

独立に切り出せるAだけが公開の経路に乗る。後日Bを出した場合はBの公開を別に見る。§2.3 の組合せ基準を決める時点と、適用が生じる時点は同一と仮定しない。

## 採用すると失うもの

部分単位の追跡が必要になる。共通の発明を構成する不可分な変更なら部分の同定が難しく、§10.4 末尾の遡及文も同じ単位で読めるかが採否の条件となる。

作成者 OpenAI Codex (ChatGPT) · AI-generated。独立した読解と採決は未実施。
