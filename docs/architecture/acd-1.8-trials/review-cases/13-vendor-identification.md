# 投稿履歴のない同梱ファイルにも識別の約束が及ぶ場合を加える

**反映先案**　1.7-63 と対1.0の68、配布用インベントリの対象例。  
**位置付け**　検討用。採決前の提案で、許諾本文・提出文・法的意見には含めない。

[対1.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/CHANGES-ACD-1.7.txt#L588-L594) ・ [対1.0](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/CHANGES-ACD-1.7-FROM-1.0.txt#L615-L626) ・ [変更50](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/CHANGES-FROM-1.7.md#L59-L59)

寄与の例だけの一覧を配布ツールに移すと、献呈者が自ら追加し、狭い通知で別条件に置いたファイルが列挙から落ちる。PR履歴をいくら調べても見つからない類型である。

## 英文案

The identification undertaking also covers material excluded by a narrower notice and included with the Work by the Dedicator or at its instance. The material need never have been offered as a Contribution. The undertaking does not turn an ordinary recipient into a curator of that list.

## 反例と判定

自分で同梱した vendor/a を有効な狭い通知で除外した場合は表示を確認する。配布物から外した vendor/b はこの事実だけでは対象に入れない。単なる再配布者に表示義務を引き継がせない。

**残る限界**　同梱物の権利処理を証明する規定ではない。単なる第三者の著作権表示と §10.2 の狭い通知を区別する。

## 照合する字句

[1.8 §10.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L557-L586) ・ [1.8 §10.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L557-L586) ・ [1.8 §10.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L518-L551) ・ [1.4 §2.6](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L168-L182)

- 1.8 §10.4 `or that Section 1.11 or a narrower notice excludes`
- 1.8 §10.4 `imposes nothing upon anyone else`
- 1.8 §10.2 `A narrower notice excludes only material it identifies`
- 1.4 §2.6 `material is excluded from being a Contribution by Section 1.9`

OpenAI Codex (ChatGPT) · AI-generated
