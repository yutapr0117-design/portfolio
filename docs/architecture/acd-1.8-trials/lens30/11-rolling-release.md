# Work を適用時点の素材に結び、後続公開を別に判定する

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## 更新型の配布先で同じ URL の将来の中身まで初回の Work に含まれるか

日々置き換わる latest で、初日はプログラム A に通知があり、翌日は通知なしの新規 B に置き換わる。§1.2 の any form and medium を配布先の同一性で読むと、著作者の異なる B まで初日の許しが及ぶと誤認しうる。

[ACD-1.8 試案 §1.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L37-L40) ・ [§1.12](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L113) ・ [§10.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L518) ・ [§7.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L401) ・ [OSD 8・版の独立性](https://opensource.org/osd)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（c2acad3ff12f）にも置換前の語列が一度ある。

空白と改行をまとめ、§1.2 の次の一箇所を置き換える。単独で 13 語から 22 語（差 +9 語）。本文は 5,169 語から 5,178 語になる。

**Before**

> the material the Dedicator applied this Dedication to, in any form and medium

**After**

> the material to which the Dedicator applied this Dedication, in any form and medium, irrespective of later replacements at the same location

## 採否を分ける二例

1. A の旧コピーを別の媒体へ移しても A の許しは変わらない。
2. 同じ場所の B は、通知を付けた継続公開等による B 自体への適用を調べる。URL の再利用だけでは足りない。

## 受け手への影響と残る問題

後続の改変部分を無条件に含めたと読む余地が狭まる。元作品の改変許諾と、追加表現の権利者からの許しを別に保つ。

**現状を残す場合**　§1.12 の時点規則と §10.2 で足りるなら、継続配布の案内で初回と更新後の二つの保存例を示す。
