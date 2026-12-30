# 検索拡張で後から注入する資料と事前学習の権利を混ぜない

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§1.8](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L78-L82) · [§1.9](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L84-L88) · [§2.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L140-L152) · [§2.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154-L179) · [§6.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L370-L376)

**審査上の焦点**　B15・新規基準 3（推論時の入力）

学習データに含まれない資料を推論時にだけ取得する処理に、学習で得た特徴という説明を流用できない。

## 境界事例

同一の固定モデルが、A では公開された Work から一段落を検索し、そのまま回答へ引用する。B では検索せずモデル内部の知識から要約する。学習時には両方とも Work を使わなかったと仮定する。

A の retrieval は §1.9 に明示される。段落のコピーは §1.8 によりそれ自体が Result から外れる。B で語が似ているだけでは今回の Work 処理があったとは言えない。

## 判断と代償

A は引用部分の複製・再配布を §2.2 で追い、モデル自体への許諾や B の由来について推定しない。外部検索サービスの利用条件や別資料の権利は残る。

## English review note

A retrieved passage can remain a copy of the Work inside a generated answer. Retrieval at inference time is processing. It does not retroactively establish that the model was trained on that passage.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd)

作成　OpenAI Codex (ChatGPT) · AI-generated
