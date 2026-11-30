---
file: .github/scripts/_lib_freeze_companions.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: .github/scripts/prepare_version_freeze.py (呼出側) / LICENSES/FROZEN.md (確定物の固定)
---

# .github/scripts/_lib_freeze_companions.py

## What

版確定で生成または役割が変わる9面の裏面を作る純粋なテンプレート。確定本文・記述子・XML、次の草案・変更表・英文一覧、旧草案と旧英文一覧のpointer、確定した変更記録を区別する。旧英文一覧が無い場合はその裏面を作らない。

## Why

旧版の裏面をfile名だけ置換すると、散文の版・日付・状態・条番号・生成コマンドが旧版のまま新fileへ複製される。確定版・前版・次版・確定日を同じ引数から導き、この再発経路を無くす。

## How

prepare_version_freeze.pyが本文・記述子・XMLと次版の資料を作った後にfreeze_companionsを呼び、返された辞書をdocs/files/LICENSESへ書く。selftest_errorsは合成版9.8/9.9/9.10を使って各役割・基準版・日付・XMLの版指定と、旧一覧が無い対照を確認する。Check 489が実行する。

## Constraints

このmoduleは本文・記述子・XML・凍結hash・投稿記録を変更しない。生成する説明へ旧版の件数・errata・条番号を複写しない。権利や提出状態の判断をテンプレートで代替しない。

## Change impact

確定処理のfileの役割や名前を変えたら、呼出側・テンプレート・役割の回帰対照を同時に更新する。確定物のXML照合では常に対象の--versionを指定する。

## Audience-specific notes

- **監査人**: 生成物のfile、canonical-ref、last-updatedとWhatを実際の版・状態に当てて確認する。
