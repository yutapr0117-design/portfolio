# 同じ処理バッチへの同居と結果の由来を区別する

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## 並列処理で同時に出力された無関係なデータまで Result になるか

変換器が ACD の辞書から語彙表を作る一方、別の入力から請求台帳を生成し、二つを同じアーカイブに出す。間接の結果を広く読むと、§5.1 の契約上の約束まで請求台帳に拡張しかねない。

[ACD-1.8 試案 §1.8](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L78-L83) ・ [§1.9](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L84) ・ [§2.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154) ・ [§5.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L300) ・ [OSD 9・独立データの範囲](https://opensource.org/osd)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（c2acad3ff12f）にも置換前の語列が一度ある。

空白と改行をまとめ、§1.8 の次の一箇所を置き換える。単独で 8 語から 20 語（差 +12 語）。本文は 5,169 語から 5,181 語になる。

**Before**

> from automated processing of the Work. A copy

**After**

> from automated processing of the Work. Sharing a processing run alone does not make independent data a Result. A copy

## 採否を分ける二例

1. 辞書で正規化した顧客名なら当該出力に入力の影響がある。間接の結果を定義から落とさない。
2. 処理の時刻だけを共有し、別の入力だけで算出した台帳は、同じ圧縮ファイルにあってもそれだけでは Result に含めない。

## 受け手への影響と残る問題

独立データに対する期待は狭まる。処理時刻や資源の共有自体が結果を変えたときは独立性を個別に判断する。

**現状を残す場合**　因果を要求する resulting from で足りるなら、別入力の台帳を §2.3(b) の特許要件で初めて外す説明は避ける。
