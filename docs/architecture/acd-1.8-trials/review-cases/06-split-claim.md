# 特許を持たず行使権だけを得た者の再移転を追えるか

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§7.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L435-L441) · [§7.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L406-L424) · [§2.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L190-L229) · [§1.7](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L66-L76)

**審査上の焦点**　B7・新規基準 3（行使権の連鎖）

§7.5 は特許請求項の行使権を列挙するが、移転を約束する主語は Dedicator。§7.2 の承継人は §1.3 上それだけでは献呈者にならない。

## 境界事例

献呈者 D が行使権を X に移し、X が和解権限を含めて Y に転売する。D が Y へ直接売る場合と比べる。いずれも §2.5(b) が届く請求項とする。

Y を §7.2(b) が直接捉えることと、X 自身に条件付きで移す積極義務があることを分離する。§1.3 による資格の不承継も確認する。

## §7.5 の局所置換案（未採決）

空白をまとめて照合する。記号 − と ＋ は本文に含めない。

```diff
- only subject to this Dedication.
+ only subject to this Dedication. Anyone bound under Section 7.2 makes the same covenant solely for interests acquired subject to it.
```

5169 → 5185 語（+16）。区切り線の下を空白で区切った単独試算。

## 判断と代償

再移転する者の義務を取得分だけに絞って明記する案。X の自己保有分に広げない。移転時の確認費用を X に生じさせ、§4.1 の例外に実質的な負担を増やすので、既存の §7.2 で足りるとの読みも採決材料に残す。

## English review note

Binding Y and requiring X to preserve the restriction on onward transfer are separate questions. The proposed addition confines the latter duty to the acquired interest. It does not dedicate X’s portfolio.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd)

作成　OpenAI Codex (ChatGPT) · AI-generated
