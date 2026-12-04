---
file: .github/scripts/retire_freeze_orphans.py
audience: ai, human, auditors
last-updated: 2026-12-04
canonical-ref: .github/scripts/rehearse_version_freeze.py (退役・修復・一覧の外の分け方 freeze_orphan_groups) / .github/scripts/prepare_version_freeze.py (確定の道具・退役の候補を一覧で出す)
---

# .github/scripts/retire_freeze_orphans.py

## What

版を確定した後、次版の空の文書（CHANGELIST・CHANGES・試作・門・逐条の下書き）を打って行き先を失った mutation を、`mutation_samples*.py` から消す道具。分け方は `rehearse_version_freeze.freeze_orphan_groups` のもの（退役 / 修復 / 一覧の外）をそのまま使い、退役の群だけを消す。

## Why

確定の道具は退役の候補を一覧で出すだけで、消すのは人の手だった。1.4 の確定（2026-11-23）も 1.5 の確定（2026-12-04）も 8 件ずつで、どちらも機械層が使い捨ての script で消した。確定のたびに同じ手作業を書き直さないため、分け方を持つ予行の関数に乗せて repo に置いた。

## How (usage)

```bash
python3 .github/scripts/retire_freeze_orphans.py --dry-run    # 消す entry の file:行 を出すだけ
python3 .github/scripts/retire_freeze_orphans.py              # 消して、新しい process で読み直して確かめる
python3 .github/scripts/retire_freeze_orphans.py --self-test  # 合成の file で 7 対照（Check 489 の表）
```

確定の branch で、`prepare_version_freeze.py` の後に回す。続けて `npm run sync-sizes`（Check 424）→ consistency の 362 が修復の候補だけになることを見る → `mutation_probe.py --license`。

## Constraints

- 一覧の外（unexpected）が 1 件でも在れば何も消さずに止まる（原因を直すのが先）。修復の候補（REVIEWERS の 444m・B3 の 460 (x)・適用中の版の逐条の 464b）は消さない —— 外向きの文を直してから anchor を合わせる。
- 消すのは entry の dict を包む文（`_MUTATIONS_TAIL.append({...})`）か list の要素の行（後ろの "," まで）だけ。entry の上のコメント行は残す。同じ名の entry が退役の数より多い・同じ行に別の要素が在る、ときは止まる。
- 消した後に、件数が退役の数だけ減ったこと・退役と一覧の外が 0 になったこと・修復の候補が変わらないことを確かめ、外れたら RED で終わる。
- 2026-12-04 に、main に 1.5 の確定を本番どおり回した使い捨ての worktree で当てた: 8 件を消し（1,384 → 1,376）、362 は修復の 3 件だけになった。

## Change impact

退役か修復かの分け方を変えるのは `rehearse_version_freeze.freeze_orphan_groups`（この道具はそれを読むだけ）。mutation の書き方（append の文か list の要素か）を増やしたら `entry_spans` と自己検査の対照を足す。

## Audience-specific notes

- 機械層: 確定の branch に足す commit の最初の 1 手。消した entry の Check の面に mutation が残るか（Check 479c / 479d）も見る。
