# 識別用の時刻と単なる時刻を働きで区別する

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## 再現可能なビルドで生成時刻を消すと識別情報の除去の授権は届くか

リリース時刻が作者配布台帳のキーでもあると仮定する。§5.2 が例示する numbers or codes に当たるかはファイル形式からだけでは分からない。ビルドを再現するための時刻正規化が問題になる。

[ACD-1.8 試案 §5.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L306-L318) ・ [§6.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L378) ・ [§6.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L383) ・ [§2.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L140) ・ [OSD 3・再ビルドの自由](https://opensource.org/osd)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（c2acad3ff12f）とは語列が異なる。先に上記の変更を反映した版で検討する。

空白と改行をまとめ、§5.2 の次の一箇所を置き換える。単独で 7 語から 10 語（差 +3 語）。本文は 5,169 語から 5,172 語になる。

**Before**

> including numbers or codes representing that information.

**After**

> including timestamps, numbers or codes when they represent that information.

## 採否を分ける二例

1. 献呈者が付けた時刻がリリース台帳で作品を識別する符号なら、許された再ビルドでの変更を授権の範囲で扱う。
2. 一時ファイルの更新時刻に識別機能がなければ、この列挙だけで権利管理情報と扱わない。第三者の署名の改変も正当化しない。

## 受け手への影響と残る問題

再ビルドする人への説明を容易にするが、時刻が常に保護対象になるとの誤解も招く。虚偽表示の例外と付与者の限定を維持する。

**現状を残す場合**　数字や符号に既に含まれると読むなら、個別形式を条文に入れず再現ビルドの事例で働きを示す。
