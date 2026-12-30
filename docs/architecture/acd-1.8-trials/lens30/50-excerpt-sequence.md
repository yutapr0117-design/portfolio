# 抜粋のまま扱う文章を文脈順に限定する

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## 原文の単語を変えずに順序を入れ替えた抜粋に元の識別子を使えるか

§10.5(b) は抜粋であることの表示と語の不変を要求する。文章の順序だけを入れ替え、例外を別の文の直後に置くと、元の語を保ったまま意味の異なる抜粋を作れてしまう。

[ACD-1.8 試案 §10.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L588-L606) ・ [§10.7](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L611) ・ [§9.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L494) ・ [§1.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L35) ・ [OSI 新規基準 1・本文の再利用](https://opensource.org/licenses/review-process)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（c2acad3ff12f）とは語列が異なる。先に上記の変更を反映した版で検討する。

空白と改行をまとめ、§10.5 の次の一箇所を置き換える。単独で 12 語から 15 語（差 +3 語）。本文は 5,169 語から 5,172 語になる。

**Before**

> a re-encoding or excerpt identified as such and leaving the words unchanged;

**After**

> a re-encoding or excerpt identified as such and preserving the words and their original order;

## 採否を分ける二例

1. 前段と末段の間を省略したことを示し元の順に掲げる場合、単なる抜粋として扱える。
2. 例外の段落を先頭へ移して一体の抜粋として配る場合は、同じ識別子を付けられる例外に頼らせない。別名で改変した文書の配布は残す。

## 受け手への影響と残る問題

対照表を作る側には出典を各抜粋に付ける手間が増える。作品自体の改変や引用に関する法上の自由に条件を追加しない。

**現状を残す場合**　順序を維持しても重要な否定語を抜けば誤解が生じる。本文を維持する場合は離れた箇所を別の抜粋として示す。
