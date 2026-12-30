# 任意の再許諾に付く原価精算と第三者への支払義務を分ける

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§2.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L140-L152) · [§1.6](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L57-L64) · [§2.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L128-L138) · [§2.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L181-L188)

**審査上の焦点**　新規基準 6・OSD 1（上流権限の取得費と追加支払）

§2.2 は許諾により保有する権利について第三者への支払を生まない範囲に限る。既に支払済みの包括料まで含めると無償で再許諾できる権利を排除しかねない。

## 境界事例

D は年初に定額を払い再許諾可能となった。A は新規の受け手を加えても請求額は不変、B は利用者一人増えるごとに第三者への債務が一件発生する。既払い分の社内按分は第三者請求から分ける。

権利の取得時と許諾を出す時のどちらが支払を発生させたかを特定する。B の外れた権利を受け手が支払えば自動取得できるとの説明は避ける。

## §2.2 の局所置換案（未採決）

空白をまとめて照合する。記号 − と ＋ は本文に含めない。

```diff
- the Dedicator may grant without breaching an obligation to, or incurring a payment to, another person.
+ the Dedicator may grant without that grant breaching an obligation to, or triggering a payment to, another person.
```

5169 → 5171 語（+2）。区切り線の下を空白で区切った単独試算。

## 判断と代償

支払を発生させる原因を grant に結びつける案。将来の利用量が年間最低額を超える場合など、間接の支払まで含めるかは別途残る。既存の may grant without で足りるなら据え置く。

## English review note

A prepaid fixed fee with no incremental charge differs from a debt arising on each new grant. Internal cost allocation alone is poor evidence of an obligation to another person. The recipient does not inherit an obligation to buy missing rights.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd)

作成　OpenAI Codex (ChatGPT) · AI-generated
