# 特許の行為別の支配に地域限定の再許諾権をどう当てるか

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§1.7](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L66-L76) · [§2.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154-L179) · [§2.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L181-L188) · [§2.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L190-L229) · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L274-L286)

**審査上の焦点**　B7・新規基準 3（地域限定の上流権限）

§1.7 の act 別判定は §2.4 の worldwide を参照する。許諾権限の地理的な限界と、受け手の所在地による差別の区別が必要になる。

## 境界事例

単一の特許請求項について、権利者から与えられた無償の再許諾権限が地域 R 内の製造に限られると仮定する。受け手の住所だけを R 外に変える場合と、工場を R 外へ移す場合を分ける。

§2.4 の全世界条件を満たせず全部外れる読みと、実施行為の場所ごとに判定する読みを比較する。いずれでも §2.5(b) は第三者の許諾を生まない。

## §1.7 の局所置換案（未採決）

空白をまとめて照合する。記号 − と ＋ は本文に含めない。

```diff
- for an act that Section 2.3 describes if it is a claim of a patent
+ for an act described in Section 2.3 where that act occurs if it is a claim of a patent
```

5169 → 5173 語（+4）。区切り線の下を空白で区切った単独試算。

## 判断と代償

地域ごとの支配と読む案を検討に残す。住所による排除を増やさず、地域内での権限を活かせる。代償は世界一律に許諾されたという期待とのずれで、§2.4 との整合が確認できるまでこの単独案の採用は保留する。

## English review note

A worldwide audience and a geographically limited licensing power are different variables. Moving the factory may matter where moving the recipient’s address does not. The covenant cannot supply the missing owner’s consent.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd)

作成　OpenAI Codex (ChatGPT) · AI-generated
