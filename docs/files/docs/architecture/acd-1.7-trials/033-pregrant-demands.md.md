---
file: docs/architecture/acd-1.7-trials/033-pregrant-demands.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/033-pregrant-demands.md

## What

ACD 1.7 の試案 033。比較元は 1.6 草案 §2.5。「出願中の利用に対する補償請求を限定して扱う」ための英文と判定例を収める。

## Why

LH-117(ii)・E106。議題117で残した部分。法定の補償の消滅を宣言せず、献呈者の約束を広げる負担を比較する。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/033-pregrant-demands.md --version 1.6 --select 33
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は +33。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。特に LH-89 の根拠を確認する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

献呈後かつ登録前の行為に、登録された請求項を当てて不行使の射程を検討する。

### For third parties

拒絶された出願や登録時に削られた請求項を仮想の特許にしない。 この試案を承認済みの条文として扱わない。
