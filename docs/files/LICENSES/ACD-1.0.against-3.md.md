---
file: LICENSES/ACD-1.0.against-3.md
audience: ai, human (新卒), 監査人, 採用担当, 学術研究者, 第三者全般
last-updated: 2026-12-28
canonical-ref: LICENSES/ACD-1.0.against.md / LICENSES/REVIEWERS.md
---

# LICENSES/ACD-1.0.against-3.md

## What

不利な事実の register（`ACD-1.0.against.md`）の**3 冊目**。1 冊目の 62–266 行に在った 10 節（「What … produced」の節と、そこで足した行 #15〜#81・67 行）を字を変えずに持つ。
新しい行はここへは足さない（伸びるのは 2 冊目 `ACD-1.0.against-2.md` の末尾）。番号は動かしていないので、**#15〜#81 は 3 冊目に、#1〜#14 と #82〜#222 は 1 冊目に、#223〜 は 2 冊目に在る** —— 番号の順と file の順は一致しない。

## Why

1 冊目が advisory（Check 495 の 600 KB）を越えた（610,145 B）。動かない節（新しい行が足されない 10 節・約 125 KB）を出せば、1 冊目は advisory の下（485,555 B）へ戻り、新しい行が伸びる 2 冊目は触らずに済む（2026-12-28・案 A・ドシエ c6f743 が本文を移し、機械層 d39bc1 が読み手を足した）。
逆側: 番号で #N を探す人は、どの冊かを番号の範囲から推せなくなる。この file の冒頭と 1 冊目の総括にその範囲を書いてある。

## How

register の file の一覧は `.github/scripts/_lib_dossier.py` の `AGAINST_FILES` だけが持つ。数える側（460 (e)/(f)/(g)・list_open_items・sync_stated_counts・find_quote_retractions など）は `against_text`（全冊をつないだ本文）か `AGAINST_FILES` を読むので、冊を足しても読み手を個別に直さない。

## Constraints

- 本文の字は移す前と同じ（移した 67 行・3 冊の行の総数 363 は移す前と同じ）。字を直すときは 1 冊目と同じ規則（状態の記法・閉じ方）に従う。
- frontmatter の `reachable-via: ACD-1.0.against.md`（Check 459c）と `last-updated`（461c）を保つ。
- バイトの予算は file-size-budget.md の BYTE-BUDGET-DATA の行（Check 495c）。

## Change impact

`AGAINST_FILES` から外すと、#15〜#81 が register から消えたように数えられる（460 の件数・list_open_items の開いた行が減る）。冊の名を変えるときは `AGAINST_FILES`・この写し・BYTE-BUDGET-DATA・README の索引を同じ commit で直す。

## Audience-specific notes

- **AI**: #N を探すときは 3 冊とも grep する（`grep -n "^| N |" LICENSES/ACD-1.0.against*.md`）。
- **審査者**: 1 冊目の冒頭に総括と撤回の条件がある。この冊は記録の続きで、独立した主張は持たない。
