---
file: .github/scripts/_lib_gate_pin.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-27
canonical-ref: LICENSES/ACD-1.5-CHANGELIST-3.md (合議の記録・議題 29) / LICENSES/ACD-1.5-CHANGELIST-3.md (合議の記録・議題 31) / docs/architecture/check-repository-consistency-map.md (504)
---

# .github/scripts/_lib_gate_pin.py

## What

門の固定の印を読み、いまの草案の本文・変更の一覧・門の文・指示文の sha と照らす関数（Check 504・確定の道具・`moved_clauses.py --pin` が共有）。

## Why

CI は浅い履歴なので sha の一致だけを見て、日数・結果・git の履歴は確定の道具が見る。同じ読み方を 2 か所に持つと食い違う。

## How (usage)

```bash
python3 .github/scripts/moved_clauses.py --pin          # 動かしたら印を書き直す（since は今日 = 数え直し）
python3 .github/scripts/check_repository_consistency.py # Check 504
```

履歴の検証はgitコマンドの成功を確認し、浅いcloneでは固定期間・過去の結果を検証済みとしない。author日付は履歴順と一致しないため、古い日付のcommitで走査を打ち切らない。各commitと親の本文を比較し、GATEファイルを削除したcommitでも過去の結果は残して読む。Check 504bが実際の一時gitリポジトリ6ケースを試し、本物の門や結果は変更しない。

## Constraints

- **2026-12-03（PR 5206 の書き直し・機械層）**: (1) 区切り（GATE-TEXT / GATE-PROMPT）は開き・閉じの印を 1 つずつ数え、ちょうど 1 組でなければ読めないとする（閉じ忘れ・孤立した閉じ・入れ子を見落とさない）。(2) 印（GATE-PIN）と結果（GATE-RESULT）の marker を `<!--` から 1 つずつ数え、読めない形を含めてどちらも 1 個であること。(3) 固定期間の履歴（`_moved_after`）に門の文と指示文を足した —— GATE.md の区切りの中だけを比べる（結果の欄・印・説明の追記は動いてよい）。日は author と committer の新しい方（議題 59）。実物の 1.5 の履歴（since 2026-11-27）では 11-29 の GATE.md の変更が区切りの外の注だけで、数えない。確定の予行の job は `fetch-depth: 0`。

- 日付つき結果が指す生の報告は、解決先がリポジトリ内のファイルで、UTF-8 の非空テキストであることを求める。空白だけ・読取り不能・repo外の絶対/相対パス・repo外へのsymlinkは証拠にしない。repo内へ解決する絶対パスとsymlinkは許す。本文の正しさや2席の実際の独立性を、この存在確認だけで認定するものではない。
- `report_selftest_errors` の11条件を既存 Check 504b で対照する。作るのは一時ディレクトリの合成報告だけで、正式な読みや固定結果を変更しない。
- 門の文は 8 つの句（結果を見た後に選んだ門・落ちたら・1.4 のまま・3 つ目の門は作らない・1 回だけ・PARTLY LISTED・全員一致・別の agent）を持つ。
- 印（GATE-PIN）と結果（GATE-RESULT）は 1 個ずつ。結果が在れば数え直せない。印の days は 7 以上、印と結果の日は未来でない（Check 504）。
- 確定の道具は git の履歴で、日付つきの結果が 1 通りで、消えていないことを見る（1 回だけ）。**限界**: merge しなかった branch での読みは履歴に無いので見えない。

## Change impact

草案の本文か変更の一覧を動かす PR は、門を置いた版では印も動かす。確定の道具は、日数が残る・結果が無い・落ちた・履歴が動いた、のどれかで止まる。

## Audience-specific notes

- **新卒**: 門は GATE.md が在る版だけで働く。
- **監査人**: 数え直しは差分に必ず出る。印の since だけを昔へ書き換える形は、確定の道具が git の履歴で見る。
- **エンジニア**: 日付は UTC。履歴は author の日で見る（rebase merge は committer の日を替える）。

## Touch points

`LICENSES/ACD-*-GATE.md`・`LICENSES/ACD-*-DRAFT.txt`・`LICENSES/CHANGES-ACD-*.txt`。

## Related

- `.github/scripts/moved_clauses.py`
- `.github/scripts/prepare_version_freeze.py`
- 2026-12-25（機械層・固定の予行）: 門の読み手に渡す一覧と GATE-PIN の sha は `_lib_draft_counts.gate_list` で作る。題の行が 1.4 との差を名乗る 1.7 の一覧に、1.6 からの変更の冊 88 行が差し込まれていた（議題 173 の「比べる相手は 1.4 だけ」と食い違う）。
- 2026-12-27（機械層）: `pin_day_problem` を足した。印を打つ PR の since と、main に入れる日（UTC）を比べる。`safe_merge.py` が merge の直前に使う。
