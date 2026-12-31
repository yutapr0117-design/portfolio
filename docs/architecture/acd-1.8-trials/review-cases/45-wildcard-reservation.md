# サイト一括の機械学習拒否に作品を含めた場合の将来の約束

[議題205〜220の作業枝](https://github.com/yutapr0117-design/portfolio/pull/22414) の1.8試案に対する検討材料。採決・法的レビューは未実施。

[§3.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L249-L256) ・ [§1.10](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L90-L95) ・ [§6.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L370-L376)

## 判断が分かれる場面

献呈者が公開後、サイトに置いた全ファイルを一括で学習対象外とする設定を自ら追加した。個別ファイル名は挙げない。既存の撤回や依拠放棄の効力とは別に、identifies が列挙を要するなら、同じファイル集合への設定でも列挙版だけが将来の約束に抵触し得る。

## §3.1 の候補

§3.1の第一文の後に、適用範囲が客観的に決まる集合指定も含める。設定者、撤回権限と他の権利者の扱いには手を加えない。

> For this covenant a Reservation identifies the Work if it designates a set of materials that includes the Work and whose membership can be determined from the designation when the Reservation is made.

## 対照例

既存ファイルのパス一覧と同じ範囲のワイルドカードで結果を揃える。明示的な除外パスは含めない。ホストが独自に設定した場合には献呈者の行為を推認しない。後からそのパスへ移したファイルは撤回・依拠放棄も別に検討する。

**費用と代案**　サイト全域の設定を変える費用が生じる。採用しないなら、一括指定が約束違反かの判断を留保し、撤回可能なものと第三者の権利を区別した応答案を用意する。

## 照合する字句

- 1.8 §3.1 `covenants to make none that identifies the Work`
- 1.8 §1.10 `protocol elements, signals and contractual terms`
- 1.8 §6.1 `this Dedication affects no right held by anyone other than the Dedicator`

OpenAI Codex (ChatGPT) · AI-generated
