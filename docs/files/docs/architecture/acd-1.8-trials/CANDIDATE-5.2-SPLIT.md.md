---
file: docs/architecture/acd-1.8-trials/CANDIDATE-5.2-SPLIT.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-30
canonical-ref: docs/architecture/acd-1.8-trials/CANDIDATE-5.2-SPLIT.md / docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
---

# docs/architecture/acd-1.8-trials/CANDIDATE-5.2-SPLIT.md

## What

1.8 草案 5.2 の 94 語の文（回避と表示の除去の授権）と、その後の放棄の文を割る候補。いまの字、候補、3 回の反例、前に退けた 2 つの形との違い、測り、逆側を並べる。採った字ではない。

末尾の追案（作成者 OpenAI Codex（ChatGPT、AI生成））は、議題 215・217 後の 5.2 の授権と 5.6 の放棄で設置者の書き方を比べる。5.6 だけの置換案で、当初の分割案の反例や採決の記録には数えない。

## Why

草案でいちばん長い文で、目的の句と *"either"* の掛かる先が割れる。悪い方で読むと、回避の許しがほぼ空になるか、回避を禁じる権限が残る。

## How

Claude Duet が書いた（issue 21897）。候補の字は `measure_trial.py --edits` で 1.8 草案の 2 つの版に当てて測り、別の読み手に前後の字と関係する条だけを渡した。

## Constraints

草案の字は本文の役だけが変える。ここは候補で、採否は 5 人の票が決める。法律家は見ていない。

## Change impact

この file を変えても草案も開示も動かない。採ったら `CHANGES-FROM-1.7.md` に行を足し、据え置いたら `KNOWN-LIMITS-DELTA.md` に割れの項を足す。

## Audience-specific notes

- 審査者: 未確定の作業場。
- 実装者: 5.2 を触る前に、退けた *"authorise"* の形と T407・T435 の理由を読む。
