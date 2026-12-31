# 法令参照の更新だけでは過去の許しが変わらないと明記する

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## 将来の改正法を参照する文が旧行為の許諾を遡って狭めるか

引用する法律が将来置き換わり、従来と異なる方式を留保と扱うと仮定する。§1.12 は改正法を含めるが、動的な参照と過去の処理に既に及んだ許しの関係を分けていない。

[ACD-1.8 試案 §1.12](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L113-L122) ・ [§1.10](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L90) ・ [§3.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L249) ・ [§7.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L401) ・ [OSI 新規基準 8・許諾内容の完結性](https://opensource.org/licenses/review-process)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（c2acad3ff12f）にも置換前の語列が一度ある。

空白と改行をまとめ、§1.12 の次の一箇所を置き換える。単独で 7 語から 14 語（差 +7 語）。本文は 5,169 語から 5,176 語になる。

**Before**

> Laws include their amended and replacement versions.

**After**

> References to laws include amendments and replacements without thereby narrowing any permission already given.

## 採否を分ける二例

1. 後の法令が新方式の留保を設けるなら、将来の同方式も §1.10 で検討できる。
2. 新しい参照が入っただけで、昨日の処理に対する本書の許しを失わせない。強行法の効力は別に判断する。

## 受け手への影響と残る問題

契約文の更新に由来する縮小を防ぐ。過去の行為に適用される法そのものを当事者が選べるとの保証にはならない。

**現状を残す場合**　§4.1 が既に縮小を禁じているとの読みを採る場合は、参照が更新されることと適用法の時点を分けて説明する。
