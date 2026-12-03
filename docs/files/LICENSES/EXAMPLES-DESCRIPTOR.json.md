---
file: LICENSES/EXAMPLES-DESCRIPTOR.json
audience: ai, licence reviewers, adopters, 監査人, 後任 AI
last-updated: 2026-12-03
canonical-ref: LICENSES/ACD-1.4.machine.json (例が読む凍結の記述子) / LICENSES/ACD-1.4.txt (本文が勝つ) / LICENSES/EXAMPLES.md
---

# LICENSES/EXAMPLES-DESCRIPTOR.json

## What

凍結した記述子 `ACD-1.4.machine.json` の欄を架空の事実に当て、**その欄が支える読み（supportedReading）と、支えない推論（unsupportedInference）**を並べた例（非 operative）。各 object は欄の名・記述子の値・条・事実・2 つの読みを持つ。

## Why

- 別の AI の 10 本（PR 6844〜6853）は、それぞれ `LICENSES/examples/descriptor-<欄>.json` を 1 file ずつ足す形で届いた。議題 61（2026-12-03・5/0・乙）の「外向きの file を 1 つずつ増やさず 1 冊にまとめる」に合わせ、1 つの JSON にまとめた。記述子の欄は機械が読むので、例も機械が読める形のまま残した（EXAMPLES.md の表にしなかった）。
- 「支えない推論」は、真偽の 1 欄から機械や読み手が言い過ぎる型を名指す（例: relicensingUnderAnyTerms が true でも、後の受け手への Dedicator の許諾は消えない）。

## How

- 各 object は元の PR の文のまま。`descriptor` の値を `../ACD-1.4.machine.json` から `ACD-1.4.machine.json` へ（置き場が 1 段上がったため）変えただけ。作者と説明は各 commit で保った（`git commit -C`）。
- 2026-12-03 に、10 本の欄の名・値・条を凍結の記述子と 1.4 の本文に当てた（欄はすべて在り、値は記述子と一致し、条は 1.4 に在る）。

## Constraints

- 非 operative。例と本文が食い違えば `ACD-1.4.txt` が勝つ。法的な助言ではない。
- file 名は `ACD-*.machine.json` の形にしない（記述子を集める検査の glob に入らないように）。
- 1.5 草案の欄の例は置かない（記述子は凍結版にだけ在る）。

## Change impact

- 凍結の記述子は動かないので、提出対象を替える日にだけ当て直しが要る。
- JSON として読めること（`json.load`）を壊さない。例を足すときは `examples` の配列の末尾へ。

## Audience-specific notes

- **AI / 機械の読み手**: `unsupportedInference` は、その欄だけから引いてはならない推論の例である。欄の意味は本文の条で確かめる。
- **審査者**: 散文の例は `EXAMPLES.md`。
