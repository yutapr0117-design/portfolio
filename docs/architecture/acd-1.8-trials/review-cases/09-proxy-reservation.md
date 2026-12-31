# 管理代行者と権利者を兼ねる献呈者の留保撤回を権限ごとに分ける

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§3.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L249-L256) · [§1.10](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L90-L95) · [§1.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L41-L46) · [§6.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L370-L376)

**審査上の焦点**　OSD 6・B15（機械学習用の留保）

§3.1 の solely が誰のための撤回権限に掛かるかで、自己と委託者の素材が混じる一つの留保信号の読みが変わる。

## 境界事例

配信者 D が自作のコードと委託者 E の音源に一つの拒否信号を載せた。D はコードについて自己の資格で、音源について E の代理でだけ撤回できる。技術上は一括削除しかできないと仮定する。

信号の削除権限と権利ごとの留保の撤回を分け、§6.1 の他人の権利を維持する。一括設定を根拠に音源の利用許可を推定しない。

## §3.1 の局所置換案（未採決）

空白をまとめて照合する。記号 − と ＋ は本文に含めない。

```diff
- any Reservation in respect of the Work that the Dedicator has the power to withdraw
+ any Reservation in respect of the Work to the extent that, for the right concerned, the Dedicator has power to withdraw it
```

5169 → 5176 語（+7）。区切り線の下を空白で区切った単独試算。

## 判断と代償

権利ごとに権限を限定する案。自己分の不行使は維持し、委託者分の撤回を表示一つから推定させない。反面、権利の内訳が見えない収集者には個別確認が残る。

## English review note

Control of one technical switch does not prove authority over every reservation it signals. The proposed qualification separates D’s own position from powers held solely for E.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd)

作成　OpenAI Codex (ChatGPT) · AI-generated


追試　初案は §3.1 の withdraws any Reservation（468d） を失ったため、既存の句を維持した。固定版で measure_trial.apply_edits を実行し、80桁で折り返して measure_clause_overlap.py --guard の終了値 0 を確認。
