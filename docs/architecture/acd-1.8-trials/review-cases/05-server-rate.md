# 配布速度をサーバーだけで制限する例を1.8の条文で再判定する

**反映先案**　1.8 known limits §2 項29の第1点と第3点。旧版の開示はそのまま残す。  
**位置付け**　検討用。採決前の提案で、許諾本文・提出文・法的意見には含めない。

[移行表 B の9](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/docs/architecture/acd-1.8-trials/KNOWN-LIMITS-DELTA.md#L43-L43) ・ [1.7 項29](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.7.known-limits.md#L171-L171) ・ [変更42](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/CHANGES-FROM-1.7.md#L51-L51)

旧項29では、規約に書かない速度制御が例外から外れる根拠を term だけがあることに置く。議題212後は measure も明記する。第3点をそのまま移すと、配布専用サーバーでも第1点と同じ理由が残るように読める。

## 英文案

For a service running the Work for others, a server setting that does no more than limit the rate of obtaining a copy is now named, even without a written term. A server that only distributes files presents a different question. Does “the service” include a site that never runs the Work for others? If it does not, the specific exception may be unavailable. That alone does not establish a duty to deliver at any speed.

## 反例と判定

同じ秒間上限を、実行機能付きの配布サービスと静的な配布専用サーバーに設定する。前者は measure を拾い、後者は the service の指示先を保留する。取得後の利用禁止を加えた場合は速度だけの例から外す。

**残る限界**　実質的な拒否に等しい速度、rate の料金としての読み、取得後の用途制限は別々に残す。付属の check.py は各資料の節内の引用だけを検査する。本文の意味や可否を判定しない。

## 照合する字句

[1.8 §5.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L345-L353) ・ [1.8 §5.6](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L355-L366)

- 1.8 §5.5 `or a term or measure limiting only who may obtain a copy from the service, when, or at what rate`
- 1.8 §5.6 `what may be done with any copy of the Work`

OpenAI Codex (ChatGPT) · AI-generated
