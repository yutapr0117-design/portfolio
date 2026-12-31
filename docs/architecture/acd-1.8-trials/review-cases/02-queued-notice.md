# 予約送信中に寄与通知が変わったとき、どの版に署名するか

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§10.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L557-L586) · [§1.11](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L97-L111) · [§10.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L518-L551) · [§7.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L401-L404)

**審査上の焦点**　新規基準 3・6（意思表示と実行可能性）

§1.11 は送信前に見せた通知で適格性を判定する。§10.4 の署名対象は場所の通知とのみ書かれ、表示後に差し替えがあると同一性が崩れる。

## 境界事例

A 版の通知を見た操作者が投稿を予約し、待機中に受入口だけ B 版になる。両方とも同じ献呈と特許を告知するが、B は追加の権原表明を含む。再表示してから投稿した場合と比べる。

献呈が成立する時点と署名する文面を分け、表示履歴がないときに現行ページだけで署名を推定しない。追加の権原表明の独立した効力は判定しない。

## §10.4 の局所置換案（未採決）

空白をまとめて照合する。記号 − と ＋ は本文に含めない。

```diff
- the notice of the place to which it is submitted as that person's signature
+ the last notice shown for that submission under Section 1.11 as that person's signature
```

5169 → 5169 語（0）。区切り線の下を空白で区切った単独試算。

## 判断と代償

最後に実際に表示した適格通知に限定する案。予約後の無断変更に対する保護が増す。複数回表示した証拠が薄いと受け手の立証負担は増える。ログの保存を利用者の義務にはしない。

## English review note

The proposed signature follows the last qualifying notice shown before submission. A later edit at the destination cannot by itself be evidence that the operator saw the added representation.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd)

作成　OpenAI Codex (ChatGPT) · AI-generated
