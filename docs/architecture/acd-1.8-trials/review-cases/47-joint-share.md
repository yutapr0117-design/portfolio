# 共同権利者の一人が別の権利についてだけ承継人だった場合の持分を守る

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§2.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L128-L138) · [§1.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L41-L46) · [§7.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L406-L424) · [§2.7](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L240-L245)

**審査上の焦点**　B4・新規基準 3（共有持分の移転防止）

§2.1 の共有者例外が終わる条件にある is bound under Section 7.2 は、他の権利の承継だけで足りるかを明記していない。

## 境界事例

A と B が著作権 X を共有する。B は別の権利 Y についてだけ §7.2 に拘束される。A の持分放棄で B に持分が移ると仮定し、B が X の持分についても拘束される場合と比べる。

人の属性とどの持分について拘束されるかを分ける。X に関する献呈をしていない B の独自の持分に、Y の承継を理由に効力を及ぼさない。

## §2.1 の局所置換案（未採決）

空白をまとめて照合する。記号 − と ＋ は本文に含めない。

```diff
- applied this Dedication to its share or is bound under Section 7.2.
+ applied this Dedication to its share or is bound as to that share under Section 7.2.
```

5169 → 5173 語（+4）。区切り線の下を空白で区切った単独試算。

## 判断と代償

拘束の対象を当該持分に限定する案。A の放棄が遅れる可能性はある。受け手には §2.2 の許諾の独立性が残るが、共有者の同意が必要な法域の問題は残る。

## English review note

A successor bound only as to Y should not end the exception protecting a share in unrelated X. The proposed words tie the trigger to that share. They do not settle local co-owner consent rules.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd)

作成　OpenAI Codex (ChatGPT) · AI-generated
