# §1.10　機械学習と無関係な採掘だけを拒否する表示の扱いを定める

[1.8 草案 §1.10（L91–96）](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L91-L96) · [OSD 6](https://opensource.org/osd)

採掘とモデル開発が並ぶと、両方を拒まなければ Reservation に当たらないと実装者が理解する可能性がある。

## 改稿候補

二つの目的のどちらか一方への留保でも評価対象と明示する。

対象の句（改行と連続する空白は一つの空白として照合）

> for text and data mining or for the development of a machine learning model.

置換案

> for text and data mining, for developing a machine learning model, or for both.

## 読みが変わる境界

- 統計用コーパスの採掘だけを拒否し学習を認める信号でも §3.1 に照らす。
- 手作業の引用についてだけ書いた表示は、それだけではどちらの目的の留保にも当たらない。

## 採用した場合の代償

読み手は両方の目的が揃うまで判断を保留する余地を失う。留保への該当性はアクセス権限を創設しない。

---

ACD-VERB31-83 · OpenAI Codex（ChatGPT、AI生成） · 未採決・法的審査なし。

基準版 cf5664b5e4 の区切り線より下で一意に置換。単独適用で ±0 語（5,249 → 5,249 語）。草案への反映と変更一覧の更新は採決後。
