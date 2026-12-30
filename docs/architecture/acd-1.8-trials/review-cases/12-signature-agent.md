# 提出代理人と適用本人を区別して署名の説明を直す

**反映先案**　1.7-62 と対1.0の67の署名文。  
**位置付け**　検討用。採決前の提案で、許諾本文・提出文・法的意見には含めない。

[対1.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/CHANGES-ACD-1.7.txt#L577-L587) ・ [対1.0](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/CHANGES-ACD-1.7-FROM-1.0.txt#L605-L614) ・ [変更37](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/CHANGES-FROM-1.7.md#L46-L46)

旧一覧では会社も適用するという文の直後で署名を submitter のものとだけ書く。権限のある代理人が二社分の差分を送るとき、署名者の欄だけが旧説明に戻る。

## 英文案

Each person who applies the Dedication by Section 10.4 adopts both the submission and the destination’s notice as that person’s signature, so far as the law permits. Identify the principals who actually apply it before deciding whose signature the text describes.

## 反例と判定

二社が提出を授権し、片方だけが提出時に適用を明示的に留保したとする。残った一社を署名の主体として数え、送信操作だけを理由に代理人を追加しない。代理人自身も適用する場合は別に数える。

**残る限界**　署名の扱いから代理権を推定しない。通知の提示要件と署名の方式が満たされたかは別問題。

## 照合する字句

[1.8 §10.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L557-L586) ・ [1.8 §10.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L557-L586) ・ [1.4 §2.6](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L168-L182)

- 1.8 §10.4 `Each person applying this Dedication under Section 10.4 adopts`
- 1.8 §10.4 `as that person's signature`
- 1.4 §2.6 `the person making it becomes a Dedicator`

OpenAI Codex (ChatGPT) · AI-generated
