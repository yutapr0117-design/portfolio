---
file: docs/architecture/acd-1.7-trials/README.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-1.6-SEVENTH-CLARITY-TRIAL.md / .github/scripts/measure_trial_book.py / .github/scripts/_lib_draft_markers.py
---

# docs/architecture/acd-1.7-trials/README.md

## What

1.7 向け試案 001〜100 の初版の英語差分、対応 Issue / PR、比較元と選択結果を 1 冊に収めた索引。

## Why

単独の短縮の和からは、引用の重複や長文数、別の条文の組合せで起きる変化を判定できない。既存の T441 第 1 組と試案 092 の競合を明示する。

## How (usage)

リポジトリのルートで本文の再現手順を実行する。1 案だけなら次の形で番号を指定する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/README.md --version 1.6 --select 92
```

## Constraints

1.6 草案を固定して比較する。1.7 の確定・適用・外部申請には使わない。組 B のみ第 7 冊 275 節の第 1 組を追加する。

## Change impact

試案本文の初版を参照するスナップショット。再計測時には語数・条の順序・参照・504・362・468u/d/r・(u) を同じ入力で照らす。

## Audience-specific notes

### For AI agents

1〜100 の番号はこの索引内の番号。既存試作台帳の節番号に合流させない。

### For human engineers

A・B・C の比較から始め、現行の根拠を変えない範囲と判断を要する変更を分ける。

### For third parties

既存の承認済みライセンスに対する相違は利用需要の証明とは異なる。法的効果もこの測定だけでは保証されない。
