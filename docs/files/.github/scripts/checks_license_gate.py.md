---
file: .github/scripts/checks_license_gate.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/ACD-1.5-CHANGELIST.md (合議の記録・議題 29 / 31) / docs/architecture/check-repository-consistency-map.md (504)
---

# .github/scripts/checks_license_gate.py

## What

出す版を替える前の最後の門（`LICENSES/ACD-<版>-GATE.md`）の固定が保たれていることを守る Check 504 だけを持つ split module。

## Why

議題 29 の丁 = 門を次の読みの前に固定し、7 日置き、未使用の読み手 2 体で 1 回だけ読む。動かしたのに数え直さない形・結果の後に固定し直す形・門の文を薄めた形を止める。

## How (usage)

```bash
python3 .github/scripts/moved_clauses.py --pin          # 現行の条件で許可された読前の再固定だけ
python3 .github/scripts/check_repository_consistency.py # Check 504
```

504b は HIGH の条件に加え、EFFECT-DIFF の移動診断を一時領域の 12 対照で検証する。最後の門が無い版の再読案内は保ち、門が在る版では結果の前後とも旧手順を再読の許可として返さない。結果後の本文移動は、その門で確定を続けられないと案内する。変更なしの対照も置き、実物の門や印には書き込まない。

## Constraints

効果差の12診断対照では、合成commitの読出しを記録の候補本文へ結び付ける。当て直した印は候補本文、それ以外は読んだ旧本文を返し、診断の比較に別の候補commitとhashの不一致を混ぜない。

- 門の文は 8 つの句（結果を見た後に選んだ門・落ちたら・1.4 のまま・3 つ目の門は作らない・1 回だけ・PARTLY LISTED・全員一致・別の agent）を持つ。
- 印（GATE-PIN）と結果（GATE-RESULT）は 1 個ずつ。結果が在れば数え直せない。

## Change impact

固定対象と印の不一致を直す前に、現行の門と合議がその変更を許すかを確認する。印の更新は、結果後の本文変更や再読を許可しない。確定の道具は、日数が残る・結果が無い・落ちた・履歴が動いた、のどれかで止まる。

## Audience-specific notes

- **新卒**: 門は GATE.md が在る版だけで働く。
- **監査人**: 数え直しは差分に必ず出る。印の since だけを昔へ書き換える形は、確定の道具が git の履歴で見る。
- **エンジニア**: 日付は UTC。履歴は author の日で見る（rebase merge は committer の日を替える）。

## Touch points

`LICENSES/ACD-*-GATE.md`・`LICENSES/ACD-*-DRAFT.txt`・`LICENSES/CHANGES-ACD-*.txt`。

## Related

- `.github/scripts/moved_clauses.py`
- `.github/scripts/prepare_version_freeze.py`
