---
file: .github/scripts/_lib_canonical_ref_claims.py
audience: ai, human, auditors
last-updated: 2026-12-04
canonical-ref: .github/scripts/checks_license_declaration.py (Check 444m の canonical-ref の枝) / LICENSE (適用する版の単一ソース)
---

# .github/scripts/_lib_canonical_ref_claims.py

## What

冒頭の front matter の `canonical-ref:` の行で、凍結版の本文（`ACD-x.y.txt`）に付けた括弧の注が「いま適用している」と現在形で述べるとき、その版が実際に適用している版かを照らす（Check 444m の枝・BLOCKING）。対象は LICENSES/*.md と docs/files/LICENSES/*.md。

## Why

444m は本文の段落を読み、冒頭の front matter を読まない。1.5 の適用（2026-12-04）の後も、FAQ・FAQ-2・QUESTION-INDEX の canonical-ref が「ACD-1.4.txt (このリポジトリが適用する確定版 …)」「(the licence applied here …)」のまま残った（ドシエが見つけて #7414 で直した）。この道具を作って全面を回すと、mirror の 3 冊（FAQ.md.md・README.md.md・REDLINE-1.0-TO-1.4.txt.md）にも同じ注が残っていた。

## How (usage)

consistency の Check 444m の中で回る（`stale_claims(files(ROOT), 適用の版)`・自己検査 6 対照）。

## Constraints

- 現在形の語（このリポジトリが適用する・適用している・適用中・applied here・this repository applies・we apply）の形だけを見る。言い換えた主張は拾わない。
- 注が日付（YYYY-MM-DD）を持てば経緯の記述として見ない（「applied here from 2026-11-23 to 2026-12-04」）。
- 確定の道具は注を置換しない（「出す版」と「適用の版」が分かれた日に注の向きが決まらない）—— 確定の日に人が直す。

## Change impact

444m の本文の段落の語（_say444m）を広げたら、こちらの語（_CLAIM）も合わせるかを見る。

## Audience-specific notes

- 確定の日: この枝が赤くなったら、注を「出す版」にするか、日付つきの経緯にする。
