---
file: .github/scripts/_selftest_redline_matching.py
audience: ai, human, 監査人
last-updated: 2026-12-01
canonical-ref: .github/scripts/make_redline.py / .github/scripts/checks_ci_verify.py (Check 489)
---

# .github/scripts/_selftest_redline_matching.py

## What

条の本文類似を使う redline の対応が、同率候補を番号順で決めないことを照合する。関数への明示入力と、一時ファイルから実 CLI を動かす対照を持つ。

## Why

別番号の条が同じ比率で似ている場合、旧処理は番号の辞書順で一つを選んだ。その選択は差分での新設・削除の分類にも波及する。入力の条番号重複や、明示対応表の破損とは別の問題である。

## How

`python3 .github/scripts/_selftest_redline_matching.py`。任意の checkout を位置引数に指定できる。`--json` は各条件の結果を出し、いずれの出力形式でも不一致があれば非ゼロ終了する。Check 489 からも実行する。

## Constraints

- 同じ旧条から二つの新条、二つの旧条から同じ新条、双方の同率、非同文の同率を検査する。正常な一意対応、端点を共有しない同率、閾値未満、別の節、表又は高い比率で先に使った端点を対照に含める。
- 通常出力、`--changed-only`、`--context 8` で、曖昧な場合は stdout を出さず終了2になり、stderr に候補番号が残ることを確認する。
- 合成の本文と対応表は一時ディレクトリにだけ書く。CLI 前後の入力 SHA-256 を照合する。凍結正文、固定草案、変更一覧、正式な読みや GATE 記録は変更しない。
- 比率が一意なら法的な対応も正しいと認定する検査ではない。意味や移行理由は人が確認する。

## Change impact

推定の閾値又は入力規則を変更した場合、期待する対応と失敗条件を本文比較の仕様から再確認する。件数だけを満たすために曖昧な候補を受け入れない。

## Audience-specific notes

審査資料を作る担当者は、候補を診断された場合に本文と移行理由を再確認する。対応が一意な正常例を止めないことと、曖昧な例を成功にしないことを両方検査する。

## Related

`docs/files/.github/scripts/make_redline.py.md`、`docs/architecture/check-repository-consistency-map-2.md`。
