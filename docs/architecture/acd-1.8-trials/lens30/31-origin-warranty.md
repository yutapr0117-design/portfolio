# 生成部分の権利に関する文から出所の認証を切り離す

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## 権利の有無に関する無保証は生成経路を認証するものか

アーカイブが人手で作られたコードを自動生成物として扱い、再配布者が §3.2 自体をその来歴の証明に使う。権利の存否と機械で作ったという事実の二つを同じ保証として読む危険がある。

[ACD-1.8 試案 §3.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L258-L266) ・ [§8.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L450) ・ [§6.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L383) ・ [§1.6](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L57) ・ [OSI 新規基準 4・生成由来の表明](https://opensource.org/licenses/review-process)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（c2acad3ff12f）とは語列が異なる。先に上記の変更を反映した版で検討する。

空白と改行をまとめ、§3.2 の次の一箇所を置き換える。単独で 9 語から 15 語（差 +6 語）。本文は 5,169 語から 5,175 語になる。

**Before**

> You need not determine which parts are so generated.

**After**

> This Section does not certify provenance. You need not determine which parts are so generated.

## 採否を分ける二例

1. 生成記録が存在しなくても、どの行を機械が作ったかの判定を許諾の前提にはしない。
2. 出所に関する個別の署名付き説明が付いている場合、その真偽や効力を §3.2 だけで否定しない。

## 受け手への影響と残る問題

受け手は来歴の保証を本文から引き出せないことが分かる。別に示した作者情報の真偽や他人の権利は依然として不明な場合がある。

**現状を残す場合**　provenance が広すぎる場合は、権利の保証と生成記録の証拠価値を分ける採用者向けの記述にとどめる。
