# 受け手同士の利益が反対になるとき解釈優先条項をどう使うか

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§9.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L480-L485) · [§4.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L288-L291) · [§1.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L48-L50) · [§7.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L406-L424)

**審査上の焦点**　新規基準 2・3（受け手間の対立）

§9.1 の You が全受領者を含むため、「より多く得る人」の選び方が条文だけでは一つに定まらない場面を切り分ける。

## 境界事例

ライブラリを入手した配布者 R が独自の追加部分を作り、有料の再配布条件を提示した。次の受け手 S は R の条件が元のライブラリにも及ぶと争う。R が追加部分を別途献呈した場合も比べる。

§4.3 で元の許しと追加部分を先に分離する。§9.1 を誰か一人の利益最大化や別契約の解消に使わない。R が献呈者となった範囲は別の立場である。

## §9.1 の局所置換案（未採決）

空白をまとめて照合する。記号 − と ＋ は本文に含めない。

```diff
- and the reading giving You more prevails.
+ and the reading giving You more prevails for each permission considered separately.
```

5169 → 5174 語（+5）。区切り線の下を空白で区切った単独試算。

## 判断と代償

権利の出所と行為を一組ずつ評価する明文化案。束で読んだ方が広い許しになる場合に不利益を生むため、まず説明例で解決し本文の変更は保留する。

## English review note

Separate the grant on the original from the distributor’s terms on additions before using the interpretive rule. A distributor can occupy a different capacity as to its own contribution.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd)

作成　OpenAI Codex (ChatGPT) · AI-generated
