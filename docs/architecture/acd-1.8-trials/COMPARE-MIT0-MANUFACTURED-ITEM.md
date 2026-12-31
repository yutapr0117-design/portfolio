# ACD 1.8 と MIT-0　ソフトを受け取らず完成品だけを買った人が頼れる約束はあるか

1.8 の申請資料を作るための比較案。提出対象の変更や採決を意味しない。例は仮定で、実際の採用例や法律家の意見ではない。

## 条件を固定する

設計プログラム S を工場だけが入手する。工場が §2.3 所定の行為によって作った部品 P を別会社が仕入れ、その顧客には P だけが届く。顧客は S の複製も文書も受け取らないとする。

## どの文が結論を変えるか

- [MIT-0 原文](https://opensource.org/license/mit-0)　ソフトと関連文書のコピーを取得する人に広く許しを与える。工場はその前提を満たす。P だけを購入した人を、コピーを受け取った人と扱う根拠はこの事実だけからは出ない。
- **ACD 1.8**　§7.4 は所定の行為で作られた物を間接に取得した人にも、法の許す限り約束の受益者として依拠する道を置く。対象行為と請求の関係は §2.5(b) でさらに確認する。

## 反対例

購入者にも制御コードのコピーが同梱されれば MIT-0 の取得の前提は変わる。反対に、完成品が §2.3 所定の行為で作られたと説明できなければ、完成品の購入だけから §7.4 には進めない。

受益者を名指す差だけが残る。全製品に及ぶ特許許諾や、裁判での救済の確実性までは主張できない。

## Reviewer note

Trace what the buyer actually received. Section 7.4 names an indirect acquirer of an item made by a qualifying act as an intended beneficiary. The separate question is which promise protects that buyer against the particular claim.

[1.8 main L435–438](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L435-L438) · [1.8 main L210–216](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L210-L216) · [#22414 L430–433](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L430-L433)

[新規基準7](https://opensource.org/licenses/review-process) · [OSD 7](https://opensource.org/osd) · 作成　OpenAI Codex（ChatGPT） · AI-generated
