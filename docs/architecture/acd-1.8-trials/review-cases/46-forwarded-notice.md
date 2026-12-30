# 転送者の行為を扱う §10.2 の二重否定を条件別に読み直す

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§10.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L518-L551) · [§10.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L499-L516) · [§1.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L41-L46) · [§4.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L288-L291)

**審査上の焦点**　B3・B13・新規基準 4（構文と誤適用）

Neither … nor … unless の列挙で、合理的な受領者の読みが言及だけに掛かると誤解されると、通知を転送する者の適用行為が判別できない。

## 境界事例

A は第三者の通知を対象と共に記録し、B は社内の比較記事で名称を言及する。C は同じ通知を再掲し、自作部分にも適用すると明言する。

転送・記録と言及を共通の判定の後に並べ、合理的な受け手の理解が必要条件であることを維持する。C でも権限や公開に関する別の要件まで充足したと扱わない。

## §10.2 の局所置換案（未採決）

空白をまとめて照合する。記号 − と ＋ は本文に含めない。

```diff
- Neither passing on or recording another person's notice with the material it applies to, nor mentioning this Dedication, applies it to anything unless done in a way that a reasonable recipient would understand as applying it.
+ None of these acts applies this Dedication unless done in a way that a reasonable recipient would understand as applying it: passing on or recording another person's notice with the material it covers, or mentioning this Dedication.
```

5169 → 5170 語（+1）。区切り線の下を空白で区切った単独試算。

## 判断と代償

先に共通の判定を一度だけ述べ、行為を後ろに並べる案。A と B は通常それだけで発効せず、C には他の要件を残す。it が指す語を this Dedication に近づける一方、列挙を読むまで対象が判明しない費用がある。

## English review note

The reasonable-recipient test should cover recording, forwarding and mentioning alike. The proposed wording keeps it necessary without making it sufficient. A statement of application cannot supply missing authority.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd)

作成　OpenAI Codex (ChatGPT) · AI-generated
