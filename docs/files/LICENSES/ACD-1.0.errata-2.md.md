---
file: LICENSES/ACD-1.0.errata-2.md
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/ACD-1.0.errata.md / LICENSES/README.md
---

# LICENSES/ACD-1.0.errata-2.md

## What

ACD-1.0 の既知の欠陥の表の続き（E59 から）。2026-11-30 に `ACD-1.0.errata.md` から移した。

## Why

`ACD-1.0.errata.md` が byte の advisory（160,000・Check 495）を越えた（201 KB）。mutation の anchor が前半（E1・E22・E41・E54・E55・E58）と冒頭に在るので、後半を移すと付け替えが 0 になり、新しい行がこちらの末尾に行くので親は伸びなくなる（d7 の全数・2026-11-30）。

## How (usage)

新しい E はこの file の表の末尾に足す。件数の 3 つの文（冒頭）と番号の索引は親に在る —— 道具（sync_stated_counts など）は親の文を書き直し、行は `_lib_dossier.ERRATA_FILES` の両方の冊から数える。

## Constraints

- 行は移す前と一字も変えていない。
- 「閉じた / 開いている」では分けていない（審査者が読む台帳が欠陥の少ない文書に見えるため・7e）。

## Change impact

- 行を名指す文書は、E の番号で引けば親の索引で辿れる。

## Audience-specific notes

### For AI agents（次担当）

- 親の表に行を足さない（親が再び advisory を越える）。

### For human engineers（新卒レベル）

大きくなった欠陥の一覧の後ろ半分を、別のファイルに分けたもの。

### For third parties / auditors

内容は分ける前と同じで、置き場所だけが変わった。番号から探すときは親の索引の段を見る。
