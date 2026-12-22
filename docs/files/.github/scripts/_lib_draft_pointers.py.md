---
file: .github/scripts/_lib_draft_pointers.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-23
canonical-ref: .github/scripts/checks_license_draft.py (Check 468)
---

# .github/scripts/_lib_draft_pointers.py

## What

Check 468 の面のうち、版の pointer と作業場を照らす 4 面の本体。`checks_license_draft.py` が元の位置から 1 行ずつ呼ぶ。

| 面 | 照らすもの |
|---|---|
| `face_468k` | 「いまの作業場」を現在形で名指す記述（LICENSES/ の md・その mirror・checks_license_* の mirror）が、作業中の草案を指す |
| `face_468p` | 凍結した草案の pointer が「次版の作業場は X」と断定するなら、X が作業中の草案である |
| `face_468t` | frontmatter の canonical-ref が、凍結した草案の pointer を読み先として指さない |
| `face_468v` | 草案の冒頭が述べる最新の凍結版・適用中の版・pin された版の一覧が、実物（LICENSES/ の確定版と LICENSE）と合う |

## Why

2026-12-23 に `checks_license_draft.py`（863 / 900 行・12 月に 24 commit）から移した。Check 468 は 1 つの `# ── 468.` 区間なので、面を module 間で分けられない。468n・468s（`_lib_draft_counts.py`）、468y・468z（`_lib_draft_faces.py`）、468af〜ah（`_lib_draft_advisory_checks.py`）と同じ手で、面の本体だけを helper へ移した。4 面は版を確定する日にだけ古くなる所を守るので、1 か所にまとめた。

## How

各関数は誤りの文の一覧を返す（空なら通る）。`checks_license_draft.py` は `_bad468 += face_468k(ROOT, _dr468)` の形で、元の見出しの位置から呼ぶ。この file を変える PR には、`safe_merge.py` の REHEARSE_TRIGGER（`_lib_draft_\w+`）が確定の予行を回させる。

## Constraints

- 移した日に、本体が字下げ（4 つ浅く）以外は元と同じことを確かめた（変数名も元のまま）。残りの 762 行も元と同じ。
- 4 面は `ROOT`・作業中の草案の path・その本文・本文の区切りだけを読み、外へ名を残さない（AST で数えた）。
- 対照（移した日）: 4 面それぞれの古い状態を写しの上で作ると、main と branch で同じ文の RED になった。

## Change impact

面の規則を変えると、版を確定する日の追従の漏れの捕まえ方が変わる。`prepare_version_freeze.py` と `rehearse_version_freeze.py` の docstring が 468k・468t を名指すので、規則を変えたらそちらの説明も確かめる。

## Audience-specific notes

- **ai**: 面を足すときは、ラベル（`468k:` の形）を誤りの文の頭に置く。見出しは `checks_license_draft.py` の `# ── 468.` 区間に置く。
- **監査人**: 4 面は記述と実物の一致を見るだけで、その記述が正しい方針かは見ない。
