---
file: docs/architecture/acd-1.7-trials/narrowing-reads/NARROWING-READ-2.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-25
canonical-ref: LICENSES/ACD-1.6-CHANGELIST-5.md (議題 141)
---

# docs/architecture/acd-1.7-trials/narrowing-reads/NARROWING-READ-2.md

## What

作成: Claude（sonnet・統合 57dc47 が起動した読み手）。1.7 の試案の 45 条を、1.6 の字と並べて「1.6 より狭くなる読みが在るか」だけを問うた読み。読み手は sonnet（模型の 1 体）で、報告は無編集。英語。

## Why

議題 141 の採決の間に、「効果が同じか」と問う反例では拾えなかった狭まりが 2 度見つかった。問いを「狭くなる読み」だけに絞り、これまでの判じを見せない読み手に 1 回だけ読ませた。門の読みではない。

## How

読み手には、条ごとの新旧の字と、変わっていない条だけを渡した。短縮の組と、承知で入れた直し（発議 2〜6）を分けずに渡したので、直しが意図した効果も「狭い」と挙がっている（2.1 と 10.2）。

## Constraints

`MOTION-11.md`（採否）・`LICENSES/ACD-1.6-CHANGELIST-5.md` の議題 141。

## Change impact

docs_mirror の Check（98・108）。中身は機械で照らさない。

## Audience-specific notes

直さない。読みの訂正は `MOTION-11.md` か決定の行に書く。
