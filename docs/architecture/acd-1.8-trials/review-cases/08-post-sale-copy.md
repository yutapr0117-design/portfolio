# 従量課金の単位を受渡しから手元の複製回数に変えると何が変わるか

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§5.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L323-L343) · [§5.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L300-L304) · [§5.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L345-L353) · [§2.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L181-L188) · [§4.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L288-L291)

**審査上の焦点**　OSD 1・新規基準 2（許諾者が後から課す対価）

§5.4(c) の for a copy と利用許諾の対価の境界を、請求書の名目だけで判定すると、手元で行う複製にも課金できるように読める。

## 境界事例

同じ一括請求で、①献呈者からミラーへ一回納品、②納品後にミラーだけで千枚複製、③献呈者のサーバーで千枚生成して納品。請求の単位を三通りに変える。

②には新たな納品も役務もない。①③の実際の役務・媒体費と、②の手元の行為だけを根拠にした支払いを分ける。第三者販売店が独自に約束する役務は別である。

## §5.4 の局所置換案（未採決）

空白をまとめて照合する。記号 − と ＋ は本文に含めない。

```diff
- in either case not for permission to use the Work
+ in either case neither for permission to use the Work nor triggered solely by Your subsequent use of it
```

5169 → 5178 語（+9）。区切り線の下を空白で区切った単独試算。

## 判断と代償

納品後の利用だけで発生する対価を切り出す。費用の配賦が必要な複合契約では、後払いの正当な納品代金まで除く危険がある。単なる支払日の違いを捉えないよう solely を残す。

## English review note

An invoice falling due after delivery can still pay for delivery. A fee triggered solely by offline copying, with no further service or copies supplied, tests the boundary of the carve-out.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd)

作成　OpenAI Codex (ChatGPT) · AI-generated
