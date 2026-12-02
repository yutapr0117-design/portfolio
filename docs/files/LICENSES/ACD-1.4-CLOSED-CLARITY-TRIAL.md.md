---
file: LICENSES/ACD-1.4-CLOSED-CLARITY-TRIAL.md
audience: ai, human (提出者), 監査人
last-updated: 2026-12-02
canonical-ref: LICENSES/ACD-1.4-CLARITY-TRIAL.md (規則) / LICENSES/ACD-1.4-SECOND-CLARITY-TRIAL.md / LICENSES/ACD-1.4-THIRD-CLARITY-TRIAL.md
---

# LICENSES/ACD-1.4-CLOSED-CLARITY-TRIAL.md

## What

1.4 草案の明瞭性の試作のうち、閉じた節を SECOND（§13・§14 の 7 節）と THIRD（§15 の 14 節）から無改変で移した冊。2026-12-02 に SECOND が 999 行・THIRD が 993 行で、1,000 行の BLOCKING（Check 365）まで 1〜7 行だった。

## Why

- 移したのは、外の冊が `SECOND §N.M` / `THIRD §N.M` の形で名指していない節だけ。名指しのある節を移すと Check 471 (d) が参照を RED にし、その参照を持つ冊（法律家への問いなど）の付け替えが要る —— 12-02 には、その冊が機械層の結合の束のために止められていたので、付け替え無しで済む節を選んだ。
- 節の番号は元の冊のまま（番号を振り直すと、T 番号と節の番号で引く記録が外れる）。元の冊の同じ位置に指し先の 1 行を置いた（見出しにすると、parser には番号の持ち主に見える）。
- THIRD §17（SECOND の反例への答え）は `list_open_items.py` が THIRD だけを読むので移していない。

## How

- Check 468y（試作の結論と逐条の行）は `ACD-1.4-*CLARITY-TRIAL.md` を glob で読むので、この冊の節も読む。
- 1 冊目（`ACD-1.4-CLARITY-TRIAL.md`）は sorted の先頭のまま（`CLARITY` < `CLOSED`）。

## Constraints

- 無改変で移した記録。直すときは元の冊と同じ規則（1 冊目の冒頭）に従う。
- 1.4 は 2026-11-23 に確定・凍結している。ここの試作は確定の前の記録で、確定した本文を変えない。

## Change impact

- SECOND 950 行・THIRD 869 行・この冊 235 行（2026-12-02）。file-size-budget の行を足した。

## Audience-specific notes

- **AI / 次のセッション**: SECOND と THIRD がまた 1,000 行に近づいたら、同じ方法（名指しの無い節を数えてから移す）を先に試す。名指しのある節を移すときは、Check 471 (d) が出す参照を全部付け替える 1 本にする。
