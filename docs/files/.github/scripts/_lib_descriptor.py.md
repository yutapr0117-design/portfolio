---
file: .github/scripts/_lib_descriptor.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: .github/scripts/prepare_version_freeze.py / .github/scripts/checks_license_surfaces.py / LICENSES/FROZEN.md
---

# .github/scripts/_lib_descriptor.py

## What

版を確定するときの、非 operative な機械記述子の生成部分。`prepare_version_freeze.py` が呼び出し、JSON の文字列を受け取る。ここでは確定・pin・書き込みを行わない。

## Why

前版が schema 2 のとき、確定日の更新が schema 1 からの移行分岐を通らず、日付と説明を持ち越していた。1.4 から 1.5 を生成すると、古い日付に加え、存在しない §15.4 と、意味の変わった §6.5 を説明が引いていた。

また、再頒布注の「改変に当たらない」一覧から、1.5 §10.5 の改行・字下げ・markup の例外が落ちていた。注へ戻し、同じ例外が再び欠けたら Check 451g が止める。

行の予算の指示に従い、修正と同時に `descriptor()` と 1.5 の条の表を確定用の本体から分けた。

## How

`descriptor(version, previous_version, body, date, licenses_dir)` が、前版の JSON を下敷きにする。日付は引数、言語と Dedication の定義の参照先は渡された本文から決める。本文の読み取りに必要な句が無ければ生成を止める。

1.5 の条の表は項目ごとに番号を持つ。旧条が複数の新条へ分かれるため、条から条への一括置換では同じ答えにならない。知らない項目を黙って残さない。

## Constraints

- 前版の承認・収録・法律家の確認を、新版の事実として引き継がない。新しい版は未確認の初期値から始め、確定の手順で外部の状態を照合する。
- Check 451g は schema 1 / 2 からの生成と、前版の承認済み状態を入れた対照を検証する。
- 凍結した成果物はこの修正で再生成しない。`FROZEN.md` の pin を保つ。

## Change impact

再頒布注を変えるときは作業中の本文を読み、Check 451g と対応する mutation の対象を合わせる。条の意味や番号が変わった場合は `measure_descriptor_carryover.py` の読み直しも必要で、番号の実在だけでは効果の一致を示せない。

## Audience-specific notes

- **AI**: 公開の呼出し口 `prepare_version_freeze.descriptor(v, prev, body, date)` は保たれている。生成試験のために確定処理全体を実行しない。
- **監査人**: Check 451g は生成時のメタデータの回帰検査であり、記述子の全項目の法的効果を認証するものではない。
