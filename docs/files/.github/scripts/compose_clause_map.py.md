---
file: .github/scripts/compose_clause_map.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-23
canonical-ref: LICENSES/CLAUSE-MAP-1.4-1.5.tsv (条の対応の 1 段) / LICENSES/ACD-1.6-CHANGELIST-4.md (合議の記録・議題 146)
---

# .github/scripts/compose_clause_map.py

## What

2 つの条の対応表（A → B と B → C の `CLAUSE-MAP`）を合成して、A → C の下書きを作る。表は `_lib_clause_map.read_clause_map` で全行を検証してから読み、A の各行の右欄の条を B → C の表で引き直す。多対は多対のまま、「—」は「—」のまま持ち越す。B の条が B → C の表の左に無ければ止まる。合成の後に `clause_map_bad` で被覆（A の全条が左に・C の全条がどこかの右に）を照らす。

## Why

外向きの冊のうち 13 冊は `clause-numbers: ACD-1.4` を宣言し、1.4 の番号で書いてある。出す版を 1.7 / 1.8 へ替える日に `renumber_refs.py 1.4 <版>` で付け替えるには CLAUSE-MAP-1.4-<版>.tsv が要るが、在るのは 1.4-1.5 だけだった。議題 146（4 / 0 / 3・2026-12-23）で、表は版ごとの 1 段（1.5-1.6・1.6-1.7）を本文が書き、機械層がそれを合成すると決めた。合成した表は下書きで、本文が A → C を直に当てて確かめてから LICENSES/ に置く。

## How (usage)

```bash
python3 .github/scripts/compose_clause_map.py 1.4 1.5 1.6                    # 下書きを stdout へ
python3 .github/scripts/compose_clause_map.py 1.4 1.5 1.6 --second <path>    # B → C の表を名指す (下書きの表など)
python3 .github/scripts/compose_clause_map.py 1.4 1.5 1.6 --out <path>       # file へ書く
python3 .github/scripts/compose_clause_map.py --self-test                    # 架空の表で 15 の対照
```

終了コード: 0 = 合成して被覆も通った、1 = 被覆の誤りがある（表は出す・誤りは stderr）、2 = 入力を読めない・表の穴。CI では回さない。

## Constraints

- 小項の畳み: A → B の右欄が小項（`2.5(c)`）で、B → C の表がその小項の行を持たず親の条（`2.5`）の行だけを持つときは、親の行き先へ畳み、注に印を付ける。小項の記号を推して持ち越さない（renumber_refs も、小項の鍵が表に無い参照を many に落とす）。
- 注は「A → B の注 ／ B → C: 引いた行の注」の形で連ねる。効果が同じことの言明は足さない。条の中身の比べ（似かたで移動を推して埋める）はしない。
- 書くのは `--out` で名指した file だけ。LICENSES/ には書かない。
- 確かめた例（2026-12-23）: CLAUSE-MAP-1.4-1.5 と、本文が書いた 1.5-1.6（#11759・条 52 + 小項 17 行）を合成すると 85 行・多対 30・— 2・小項を親へ畳んだ行 0・被覆の誤り 0。新たに 1 対 1 から多対になる 1.4 の条は §2.8 だけ（1.6 の 7.2(b) が 7.5 を引くので、本当に読み直しが要る）。§12.4 → 7.2(c)・§14.1 → 8.2(a) は小項のまま残る。宣言の 13 冊を renumber_refs 1.4 → 1.6 に（--apply なしで）当てると one 686・many 707・gone 11（1.4 → 1.5 は one 699・many 694）—— 増えた many の 13 か所はすべて §2.8 の引用。下書きの表（小項の行なし）で合成したときは、小項を親へ畳んで §12.4 も多対になった —— 小項の記号を保った段の表には小項の行を置く。
- 親の条と小項: read_clause_map は小項の行の行き先を親の鍵にも足すので、親の条を引くと親と小項が並ぶ。合成は、親が在れば同じ条の小項を落とす（「7.2 7.5 7.6」）。

## Change impact

`_lib_clause_map.read_clause_map` の検証と `_lib_draft_counts.clause_map_bad` の被覆の照らしをそのまま使う。どちらかの形が変わったら、`--self-test` と上の例を回し直す。Check 508 の ADVISORY（宣言と出す版）は、出す版まで鎖が在る冊を「付け替えられる」と数える —— 鎖の表がこの道具の下書きのままでないかは人が見る。

## Audience-specific notes

- 本文: 合成した表の頭の「【合成の下書き】」の 2 行を消すのは、A → C を直に当てて確かめた後。
- 機械層: 新しい段の表が来たら、合成して renumber_refs を --apply なしで回し、one / many / gone の数を前の段と比べて送る。

## Touch points

- `.github/scripts/_lib_clause_map.py`（表の読み）・`.github/scripts/_lib_draft_counts.py`（clause_map_bad）・`.github/scripts/moved_clauses.py`（本文の条）
- `.github/scripts/renumber_refs.py`（合成した表を読む側）・`.github/scripts/_lib_applied_clause_refs.py`（鎖の照らし・Check 508）

## Related

- `docs/files/.github/scripts/renumber_refs.py.md`
- `docs/files/.github/scripts/_lib_applied_clause_refs.py.md`
