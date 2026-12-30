# 寄与契約の例外で独自フォークの公開猶予まで求められるか

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§5.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L323-L343) · [§5.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L300-L304) · [§1.12](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L113-L121) · [§1.13](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L123-L124) · [§2.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L140-L152)

**審査上の焦点**　OSD 3・新規基準 5（例外を含む全適用形）

§5.1 は派生物を明記するが、§5.4(d) が寄与時の約定から保護する列挙は Work と Result に止まる。改変物だけの出荷を遅らせる約定について二つの読みが残る。

## 境界事例

同じパッチについて、管理者が投稿者に、①来歴の確認、②投稿者が改変した版だけは90日販売しない約束を求める。元の版の販売は自由とする。

§1.12 と §2.2 を通じて改変版の販売も Work の use と読める。その結論を §5.4(d) の列挙から直接得られるようにし、来歴確認が引き続き別扱いとなるかを比べる。

## §5.4 の局所置換案（未採決）

空白をまとめて照合する。記号 − と ＋ は本文に含めない。

```diff
- in respect of, use of the Work or of any Result.
+ in respect of, use of the Work or of any Result, or use of anything derived from the Work.
```

5169 → 5177 語（+8）。区切り線の下を空白で区切った単独試算。

## 判断と代償

§1.13 で列挙される派生物を明記する案を推す。②に対して §5.1 の保護が明確になる。反面、原作の表現を残さない派生物についても寄与の相手が契約で調整できる余地を狭め得る。無関係な新作への適用は導かない。

## English review note

A request for provenance concerns the patch. A delay on selling a fork regulates subsequent use. The proposed addition protects derivatives expressly and could therefore narrow the space for negotiated embargoes.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd)

作成　OpenAI Codex (ChatGPT) · AI-generated


追試　初案は §5.4(d) の列挙（468u） を失ったため、既存の句を維持した。固定版で measure_trial.apply_edits を実行し、80桁で折り返して measure_clause_overlap.py --guard の終了値 0 を確認。
