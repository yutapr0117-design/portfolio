# 独立して効力を持つ行為の列に undertaking を含める

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## 許諾の一つが無効になると除外された寄与を識別する約束も消えるか

§7.4 と §8.2 は covenant と undertaking を区別する。§10.4 が undertaking と呼ぶ識別の約束は §2.7 の独立性の列挙にはない。特許許諾だけが無効な場合にも、配布物中の除外箇所を受け手が追えるかが問題になる。

[ACD-1.8 試案 §2.7](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L240-L248) ・ [§7.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L430) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L557) ・ [§8.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L460) ・ [OSI 新規基準 6・実行可能な約束](https://opensource.org/licenses/review-process)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（c2acad3ff12f）にも置換前の語列が一度ある。

空白と改行をまとめ、§2.7 の次の一箇所を置き換える。単独で 6 語から 7 語（差 +1 語）。本文は 5,169 語から 5,170 語になる。

**Before**

> limitation, and covenant in this Dedication

**After**

> limitation, covenant, and undertaking in this Dedication

## 採否を分ける二例

1. 特許許諾の一部が失敗しただけで、別に成立した除外部分の識別約束まで当然に消えない。
2. 献呈自体をしていない第三者ミラーに、独立性の句だけで識別義務を新設しない。

## 受け手への影響と残る問題

独立して存続する約束が増える読みで、献呈者の負担が残りやすくなる。同じ瑕疵が双方を無効にする可能性は残る。

**現状を残す場合**　undertaking を covenant の一種と読むなら、二語を並べる他条から反対の推論が出る点を説明する。
