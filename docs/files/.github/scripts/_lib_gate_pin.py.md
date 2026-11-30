---
file: .github/scripts/_lib_gate_pin.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/ACD-1.5-CHANGELIST.md (合議の記録・議題 29 / 31) / docs/architecture/check-repository-consistency-map.md (504)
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

## Constraints

GATE-TEXT / GATE-PROMPT は、それぞれ開き印から閉じ印までの正常な1組でなければならない。正常な組の後の閉じ忘れ、孤立した閉じ印、入れ子や交差も無視しない。印の再固定も同じ境界検査で書込み前に拒否する。Check 504b の境界11対照は検査と再固定を両方通し、拒否時にfileが変わらないこと、区切り外の説明だけなら固定の内容が変わらないことを確認する。

- 固定期間は first-parent の committer 日（UTC）で照合し、古い author 日を保つ cherry-pick や古い branch の後日の採用で本文変更を隠さない。各採用 commit とその最初の親を比較し、本文を変えてから戻して main に採用しなかった branch 内の試作では日数を数え直さない。日付の逆転で走査を打ち切らない。読みの結果は全履歴から削除済みのものも読む。浅い履歴・未追跡の対象・git 失敗は検証不能として止める。
- 固定期間の対象には、草案本文・変更一覧に加え GATE-TEXT と GATE-PROMPT の内容も含める。採用履歴で変更して戻した場合も日数を数え直す。結果・固定印・説明など区切りの外だけの追記は、固定内容の変更とは数えない。
- Check 504b は一時 git の履歴11対照（採用の3対照を含む）、門/指示4対照と、架空の固定印13対照を実行する。現実の読みの実行・結果の追記・GATE-PIN の変更は行わない。

- 門の文は 8 つの句（結果を見た後に選んだ門・落ちたら・1.4 のまま・3 つ目の門は作らない・1 回だけ・PARTLY LISTED・全員一致・別の agent）を持つ。
- 印（GATE-PIN）と結果（GATE-RESULT）は 1 個ずつ。不正な形・閉じ忘れの marker も数え、正しい1個だけを選んで後続の結果を無視しない。結果が在れば数え直せない。印の days は 7 以上、印と結果の日は実在し、未来でない（Check 504）。報告のpathはfileを指す必要があり、同名のディレクトリでは満たさない。
- 確定の道具は git の履歴で、日付つきの結果が 1 通りで、消えていないことを見る（1 回だけ）。**限界**: merge しなかった branch での読みは履歴に無いので見えない。
- 履歴の `git` コマンドの失敗や起動不能は「履歴を取得できない」として止まる。現在の対象fileの履歴が空の場合も止まり、未追跡の証拠を「変更なし・過去の結果なし」と解釈しない。不正な日付・印で止まった場合も、後段で日付を再解釈して例外にしない。

## Change impact

草案の本文か変更の一覧を動かす PR は、門を置いた版では印も動かす。確定の道具は、日数が残る・結果が無い・落ちた・履歴が動いた、のどれかで止まる。

## Audience-specific notes

- **新卒**: 門は GATE.md が在る版だけで働く。
- **監査人**: 数え直しは差分に必ず出る。印の since だけを昔へ書き換える形は、確定の道具が git の履歴で見る。
- **エンジニア**: 固定期間は first-parent の committer 日（UTC）で見る。ヘッダだけの変更は本文の hash が同じなら日数を数え直さない。fast-forward の ref 更新日時は commit 履歴だけから復元できず、commit 日自体を偽った履歴も検出できない。浅い clone は `git fetch --unshallow` で履歴を取得してから回す。

## Touch points

`LICENSES/ACD-*-GATE.md`・`LICENSES/ACD-*-DRAFT.txt`・`LICENSES/CHANGES-ACD-*.txt`。

## Related

- `.github/scripts/moved_clauses.py`
- `.github/scripts/prepare_version_freeze.py`
