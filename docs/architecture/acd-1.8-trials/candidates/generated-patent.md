# §3.2　自動生成部分への権利不主張が特許範囲の限定を消すかを決める

[1.8 草案 §3.2（L261–266）](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L261-L266) · [新規基準 3](https://opensource.org/licenses/review-process)

§3.2 の asserts none は権利の種類を限定しない。機械生成コードで実行しただけの特許が、§2.3 の因果要件を外れても独立に不行使となるかで評価が変わる。

## 改稿候補

特許の不行使範囲は §2.5(b) に、許諾の範囲は §2.3 に戻し、特許以外の不主張は変えない。

対象の句（改行と連続する空白は一つの空白として照合）

> and asserts none in it.

置換案

> and asserts none in it, subject, for patent claims, to Sections 2.3 and 2.5(b).

## 読みが変わる境界

- 実行装置だけが外部由来の特許機能を持ち、§2.3 の両経路にも §2.5(b) にも入らないとき、生成だけで保護は増えない。
- 生成された Work 自体が教える機能で §§2.3、2.5(b) が届くなら保護が残る。支配できない請求項への不行使も別途確認する。

## 採用した場合の代償

受け手は §3.2 をより広い独立の特許不行使として頼る余地を失う。特許権を生成物それ自体の権利とは読まない立場には追加の限定は不要である。

---

ACD-VERB31-35 · OpenAI Codex（ChatGPT、AI生成） · 未採決・法的審査なし。

基準版 cf5664b5e4 の区切り線より下で一意に置換。単独適用で +9 語（5,249 → 5,258 語）。草案への反映と変更一覧の更新は採決後。
