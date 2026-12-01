---
file: LICENSES/ACD-1.4-THIRD-CLARITY-TRIAL.md
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: LICENSES/ACD-1.4-CLARITY-TRIAL.md / LICENSES/ACD-1.4-SECOND-CLARITY-TRIAL.md / LICENSES/ACD-1.4.txt / LICENSES/ACD-1.4-CHANGELIST.md
---

# LICENSES/ACD-1.4-THIRD-CLARITY-TRIAL.md

## What

1.4 草案の明瞭性の試作の 3 冊目。節番号は §15 から続く。試作ごとに Before / After、欠陥、逆側、測定（`--compare` / `--guard`）、採否を書く。

## Why

2 冊目が 2026-11-15 に 1,002 行で Check 365（1,000 行の BLOCKING）に当たった（1c の報告・9b が分けた）。ドシエが「SECOND-CLARITY-TRIAL.md §14.N」で引いているので、既存の節は移さず、新しい試作をこの file に書く。

## How (usage)

新しい試作は「### 15.N T番号: …」の形で足す。「変えない」「退けた」を見出しに持つ節は、Check 468y が逐条の下書きの行と照らす。

§18.4 は、米国 UCC モデル法に対応する語を置くことと、州制定法の下で保証を排除できることを分ける。Maine の消費者取引の例を FAQ A24 とそろえ、保証排除の効力を確定したとの読みを訂正した（2026-12-01）。

§18.4 の §13.2 は、UCC §2-312(2) が対象とする権原等の保証と、(3) の merchant の非侵害保証を分ける。2026-12-01 に Missouri と Pennsylvania の公式州法を照合し、後者の別段の合意・売主の要件・買主の仕様に関する別扱いを記録した。保存済みの写しは (2) の片であり、(3) まで保存したとは述べない。州法・取引・合意の当てはまりや ACD の免責の効力は、この照合だけでは確定しない。

## Constraints

- 規則は 1 冊目（`ACD-1.4-CLARITY-TRIAL.md`）の冒頭に従う。
- 節番号は 2 冊目の続きで、重ならない。

## Change impact

- この file を足したので、Check 468y は 2 冊目とこの file の両方を読む。

## Audience-specific notes

### For AI agents（次担当）

- 2 冊目の §1〜§14 を移さない（参照が切れる）。

### For human engineers（新卒レベル）

ライセンスの草案の文を書き直す試作のノートの続き。

### For third parties / auditors

採った試作は `ACD-1.4-CHANGELIST.md` の主表に記録される。
