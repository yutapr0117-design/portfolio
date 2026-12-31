# 同じ範囲を指す二つの異なる版の通知に優先順位があるか

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§10.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L518-L551) · [§10.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L499-L516) · [§4.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L288-L291) · [§7.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L401-L404)

**審査上の焦点**　新規基準 3・8（同順位の版表示）

§10.2 は狭い通知を処理するが、同一の献呈者が同一ファイル全体に二つの版を明示した場合、後に書いた版が先の許しを消すと誤読され得る。

## 境界事例

ファイル冒頭と末尾の両方に同じ D が同時に置いた通知があり、一方は 1.6、他方は 1.8 とする。いずれも独立の適用意思が明白な場合と、末尾が単なる更新履歴の場合を分ける。

同順位は narrower ではない。各通知について独立の適用事実を確かめ、履歴や引用を別の許諾と扱わない。先行して成立した権利は別の論点である。

## §10.2 の局所置換案（未採決）

空白をまとめて照合する。記号 − と ＋ は本文に含めない。

```diff
- Section 10.1 identifiers match regardless of case.
+ Section 10.1 identifiers match regardless of case. The order of equally specific notices alone does not displace either.
```

5169 → 5180 語（+11）。区切り線の下を空白で区切った単独試算。

## 判断と代償

表示順だけで適用を失わせない案。両方が適用されるときに有利な文だけをつなぐ許しは追加しない。明示的に相互排他の通知ではなお意思の個別確認が必要となる。

## English review note

Order alone should not erase an independently effective grant. A version mentioned in a changelog is different from an operative notice. Nothing in this proposal combines selected clauses from different versions.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd)

作成　OpenAI Codex (ChatGPT) · AI-generated
