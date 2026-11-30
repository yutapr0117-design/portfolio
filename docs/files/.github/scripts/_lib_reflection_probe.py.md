---
file: .github/scripts/_lib_reflection_probe.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: .github/scripts/_lib_dossier.py / .github/scripts/checks_license_stated_counts.py
---

## What

`reflection_scope_selftest()` が一時 LICENSES の62対照を実行し、誤りの一覧と対照数を返す。既存 Check 501 が呼び出す。

## Why

別の節やコード例の欄・表行・登録簿の行を、実際の反映と数える退行を拒否する。再利用する検査本体は `_lib_dossier.py`、合成入力と期待結果はこの専用 module が持つ。

## How

引数を省略すれば現行の欄・表・重複の検査を使う。旧実装の関数を `older` / `newer` / `duplicates` に渡すと、同じ入力と期待結果で差を確かめられる。コード例の除外だけでなく、コード外の実際の欄・行、共同の B 見出し、祖先へ戻る範囲、有効な参照も保つ。

## Constraints

入力は `TemporaryDirectory` 内にだけ作る。`_lib_dossier.BACKFILL_PENDING` と同じリストを使い、対照の前の内容へ戻す。見出しと反映欄、表行、参照先に共通の fence 規則を当て、登録簿の未閉じ fence は次の分冊へ持ち越さない。一般の登録簿読取関数、実資料、固定本文、正式な読みは変更しない。

## Change impact

Check 501 は対照が失敗すれば誤りとして受け取る。候補側の `suggest_reflection.py --self-test` は既存 Check 489 が別に実行する。対照数を変えたら、この説明と呼出側の mirror を同期する。

## Audience-specific notes

- **監査人**: 対照が確かめるのは節と指定先の字面上の対応。反映内容の意味や法的効果の判定には使わない。
