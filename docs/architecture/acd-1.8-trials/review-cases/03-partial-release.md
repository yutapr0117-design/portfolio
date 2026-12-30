# 秘密寄与の一部だけを先に公開したときの発効範囲を切り分ける

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§10.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L557-L586) · [§10.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L518-L551) · [§1.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L37-L39) · [§1.12](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L113-L121) · [§7.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L435-L441)

**審査上の焦点**　新規基準 3・5（部分公開と権利移転）

秘密裏に一組で送った変更の一部だけが公開されると、§10.4 の with it included が寄与全体を指すか、含めた部分ごとかで発効日がずれる。

## 境界事例

暗号化された非公開の投稿に独立の修正 P と Q を含める。公開版は P のみ採用し、翌月に Q の権利移転、その後 Q を公開する。対照は最初から二件の投稿に分けた場合。

§1.2 の可分性は Work の定義であり、一件の寄与の発効単位まで決めるか明記がない。P の早期利用、Q の未発効、Q 公開時に遡る約束を区別する。

## §10.4 の局所置換案（未採決）

空白をまとめて照合する。記号 − と ＋ は本文に含めない。

```diff
- submitted when the material it was submitted for inclusion in is first made available by anyone, with it included, as that Section states
+ submitted, for each separable part, when anyone first makes the intended host material available with that part included as that Section states
```

5169 → 5168 語（-1）。区切り線の下を空白で区切った単独試算。

## 判断と代償

可分部分ごとの案を検討する。P の受け手は全体の公開を待たずに済む一方、部分の境が争われ得る。Q の権利移転に対する §7.5 の遡及と第三者への実効性は別に審査する。

## English review note

If P ships first, the proposed rule activates P separately. It does not deem the unpublished Q public. The effect on an intervening assignee of Q remains a distinct question.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd)

作成　OpenAI Codex (ChatGPT) · AI-generated
