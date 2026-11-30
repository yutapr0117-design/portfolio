---
file: .github/scripts/_lib_mutation_interrupt.py
audience: ai, human, reviewer
last-updated: 2026-11-30
canonical-ref: .github/scripts/mutation_probe.py
---

# Mutation 検査の中断処理

## What

`mutation_probe.py` の consistency / e2e が同じ中断処理を使うための内部 helper。SIGINT / SIGTERM を受けたことを記録し、子検査を停止してから `ProbeInterrupted` で runner の既存の復元処理へ戻る。

## Why

SIGTERM の既定動作では finally が走らず mutation が残る。SIGINT で親だけを終了させても、検査の子孫が残ると復元後のソースを読んでしまう。signal handler は要求だけを記録し、復元の書込みを signal の例外で切らない。

## How

`run_probe` は CLI の間だけ handler を登録し、終了時に元の handler へ戻す。`run_command` は captured stdout / stderr と終了コードを返し、待機中に中断を確認する。Linux では親子関係と開始時刻を `/proc` から読み、別 process group の子孫も停止する。1 秒の猶予の後も生存する子孫を強制終了し、直接の子の出力を回収してから制御を戻す。通常の合否判定は runner 側に残る。

## Constraints

停止の対象は、専用 process group と、終了前の親子関係から捕捉した既存の子孫である。TERM handler が終了直前に新しい孫を生成し、探索する前に孤児化させるような任意の生成競合まで、全子孫の停止を保証するものではない。Linux 以外では `/proc` による別 group の子孫の確認は使えない。SIGKILL / 電源断、検査の外で独立して起動されたプロセスは対象外。復元の書込みが失敗した場合に、cleanup 成功の中断表示は出さない。

## Change impact

子 command の起動・終了順序を変える。通常の stdout / stderr / 終了コードと runner の合否条件は維持する。変更時には `mutation_interrupt_selftest.py --self-test` で一時ソースと実子プロセスの対照を回す。

## Audience-specific notes

- 後任 AI: handler 内で例外を投げる形へ戻すと、連続中断が復元を切る。実子プロセスの対照を維持する。
- レビュアー: PID だけでなく開始時刻を照合し、停止するのは起動した検査の子孫に限る。
- 利用者: 中断の終了コードは 130 / 143。検査の結論は未確定であり、成功とは扱わない。
