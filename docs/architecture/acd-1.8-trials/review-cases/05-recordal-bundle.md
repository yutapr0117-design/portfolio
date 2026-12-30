# 登録用紙に追加保証が抱き合わせられた場合の署名義務を限定する

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§7.6](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L443-L446) · [§8.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L450-L458) · [§8.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L460-L476) · [§2.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L181-L188)

**審査上の焦点**　B1・新規基準 6（履行可能性）

公簿が求める書面なら何にでも署名するとの読みは、権原を保証しない §8.1 と緊張する。§8.2(c) で署名拒否が争われる費用にも関わる。

## 境界事例

公簿の様式を仮定する。様式 A は許諾事実のみを記録し、様式 B は同じ欄の下に第三者権利の不存在の保証を不可分に含む。登録者の任意の添付書面は別とする。

§8.1 は本献呈の保証を否定しても、別紙で新たな保証をする義務まで否定するか曖昧。B を断る場合と A も拒む場合で救済を分ける。

## §7.6 の局所置換案（未採決）

空白をまとめて照合する。記号 − と ＋ は本文に含めない。

```diff
- The Dedicator need not thereby make public an identity
+ The Dedicator need not give a new warranty by signing. The Dedicator need not thereby make public an identity
```

5169 → 5179 語（+10）。区切り線の下を空白で区切った単独試算。

## 判断と代償

新規の保証に限って拒否を認める案。単なる既存許諾の確認に及ぼさない。分離できない公簿では受け手が登録の利益を失う。特定国の公簿の実在や登録の要否は前提にしない。

## English review note

The proposed exception covers a new warranty embedded in a mandatory form. An ordinary confirmation still calls for signature. If the register will not split the form, the recipient may lose the benefit of recording.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd)

作成　OpenAI Codex (ChatGPT) · AI-generated
