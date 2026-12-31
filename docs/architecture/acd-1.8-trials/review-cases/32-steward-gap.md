# 管理者が同じ版番号を草案の間だけ使い回せる範囲を限定する

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§10.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L588-L605) · [§10.6](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L607-L609) · [§10.7](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L611-L614) · [§9.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L494-L495)

**審査上の焦点**　B12・新規基準 1（識別可能な確定版）

§10.5(c) の draft identified as such を後から付けられると読むと、公開済みの確定版の番号を再利用できる余地が生じる。

## 境界事例

前任者が草案と表示して初めて出した版と、確定版として公開した後にサイト上で草案と呼び直した版を比べる。どちらも次の管理者が同じ番号を再利用したいとする。

例外に入れる草案表示の時点を固定する。読者が保存した原本と後付けのウェブ表示が違う場合に、元の配布資料を証拠として扱う。

## §10.5 の局所置換案（未採決）

空白をまとめて照合する。記号 − と ＋ は本文に含めない。

```diff
- other than a draft identified as such, has borne.
+ other than a draft identified as such when first published, has borne.
```

5169 → 5172 語（+3）。区切り線の下を空白で区切った単独試算。

## 判断と代償

初回公表時に草案と分かったものだけ除外する。単なる表示漏れでも番号を捨てる費用があるが、後から確定版を上書きできる読みを減らせる。旧版の Work に新版を自動適用しない。

## English review note

The exception would depend on how the earlier text was identified when first published. An accidental omission may cost a version number. Relabelling a released version later would not free its number for reuse.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd)

作成　OpenAI Codex (ChatGPT) · AI-generated
