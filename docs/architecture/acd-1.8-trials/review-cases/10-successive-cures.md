# 他国の無効判断が別の国での許諾まで削らないようにする

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§9.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L487-L492) · [§2.7](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L240-L245) · [§9.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L494-L495)

**審査上の焦点**　新規基準 5・OSD 5（部分無効の地域的な射程）

§9.2 の there only は切離しを限定する。先に行われる最小限の修正が異なる法域の解釈に使われた場合、条文変更と説得資料をどう区別するかが残る。

## 境界事例

仮に甲国が特定の放棄を短縮して有効化し、乙国が元の文言をそのまま認めるとする。丙国では修正が許されず切離しだけが可能とする。

§2.7 の独立性と §9.2 の there を合わせれば乙国への自動波及は読みにくい。甲国の判断が乙国で資料として参照されることまでは排除しない。

## §9.2 の局所置換案（未採決）

空白をまとめて照合する。記号 − と ＋ は本文に含めない。

```diff
- reformed there as little as necessary
+ reformed there only, as little as necessary
```

5169 → 5170 語（+1）。区切り線の下を空白で区切った単独試算。

## 判断と代償

修正と切離しに同じ地域限定を付ける短い案。現行文の there と末文で十分との読みが強く、語数を優先するなら据え置く。国境を越える判決の効力そのものを制御できるとは書かない。

## English review note

The example permits reformation in A, the original grant in B and local severance in C. A court using another decision as persuasive evidence is a different question from the text changing everywhere.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd)

作成　OpenAI Codex (ChatGPT) · AI-generated
