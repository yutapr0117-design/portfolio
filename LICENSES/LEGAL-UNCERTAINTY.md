---
file: LICENSES/LEGAL-UNCERTAINTY.md
audience: 次のセッションの実装者（一次読者）/ 監査人 / 法律家
last-updated: 2026-12-30
canonical-ref: .github/scripts/measure_legal_uncertainty.py（数える道具）/ LICENSES/QUESTIONS-FOR-COUNSEL.md / LICENSES/ACD-1.0.jurisdictions.md
---

# 法的解釈の不確実性の台帳 —— 節ごとに開いている法的な問いと、基準線からの増減

**なぜ在るか**: オーナーの依頼（2026-11-16）「ACD-1.4-DRAFT.txt の法的解釈の不確実性を『５人』で減らし続けてください」。
「減らし続ける」の進み具合を数で言うための台帳で、数は `python3 .github/scripts/measure_legal_uncertainty.py` が出す（ここに手で書き写さない）。

**数えるもの**（節ごと）: Q = 法律家への問い、P = 実務家への問い、J = jurisdictions の「確立していないこと」の段、E = 開いている errata、
R = THIRD の第 18 節 の記録の行（① どこでも真 / ② 語を変えれば法域に依らなくできる / ③ 語では消せない）、狭まった = 第 18 節の行のうち状態が「出典あり」か「本文で消えた」。

**第 18 節の記録の行の形**（5 人の決め・道具はこの形だけを読む）:

```
- §14.1 | 命題: <その条が頼る法の命題> | ② | 状態: 出典あり | 法源: rounds/<file>
```

状態は 出典なし / 出典あり / 本文で消えた / 法律家のみ のどれか。法源が複数あるときは「・」でつなぐ（道具は 1 つずつ在るかを確かめる）。道具は、基準線を置いた commit の時点の問いと今の問いを比べ、足された問いと消えた問いを（種類・節・鍵で）並べて出す —— 数の増減が、問いを分けたことによるのか、新しい不確実性が見つかったことによるのかを読むため（2f の依頼・2026-11-16）。「出典あり」の行は `LICENSES/` からの相対の法源の file を書く（無ければ道具が ⚠ を出し、終了コードが 1 になる）。

**この台帳が establish しないこと**: 問いの数が減ることは、法的な不確実性が減ったことの必要条件でも十分条件でもない。問いを狭めずに消した（統合した・書き換えた）だけなら数は減るが、不確実性は減らない。逆に、一つの問いの射程が狭まっても問いとしては残ることがあり、別の問いを発見すれば総数は増えうる。改善を述べるときは、どの命題が、どの出典または本文の変更で、どこまで狭まったかを、第 18 節の状態の欄と残る問いを並べて示す。「出典あり」も、その出典が命題をどこまで支えるかを読まずに、解決済みや法的な確実性を意味するものとして数えない。

たとえば、§4 の許諾の有効性を問う jurisdictions の同じ段に法源とその射程の読みを足しても、問いを残す限り J は 1 のままで、法源を挙げた段を数える J出典だけが 0 から 1 へ増える。この対照は件数の不変と確認の進展が両立することを示す。法源のファイル名があるだけで法的な問いが解決したとは言えないので、不確実性を狭めたと主張するときは、何が確認でき、何が未確認で残ったかをその段や第 18 節の状態の欄とともに示す。

**基準線**（2026-11-16・`--pin` で書き込んだ。書き換えるのは 5 人が決めた日だけ。列は道具の KEYS の順: Q P J E R R① R② R③ 狭まった）:

<!-- BASELINE-DATA
1 1 2 2 0 0 0 0 0 0
2 2 1 5 0 0 0 0 0 0
3 1 0 2 0 0 0 0 0 0
4 1 0 4 0 0 0 0 0 0
5 2 0 0 0 0 0 0 0 0
6 1 2 1 0 0 0 0 0 0
7 0 0 0 0 0 0 0 0 0
8 2 2 0 1 0 0 0 0 0
9 0 0 1 0 0 0 0 0 0
10 0 0 0 0 0 0 0 0 0
11 1 0 0 0 0 0 0 0 0
12 2 0 3 0 0 0 0 0 0
13 0 0 0 0 0 0 0 0 0
14 1 0 1 0 0 0 0 0 0
15 1 0 2 0 0 0 0 0 0
16 1 0 0 0 0 0 0 0 0
-->

## Measurement identity gate (2026-12-30)

The 2026-11-16 BASELINE-DATA block stores counts and, after the later pin change, item keys, but it does not store the source commit or blob identities. It is therefore a historical measurement, not evidence that the current submission text has the same uncertainty. The purpose statement names ACD-1.4-DRAFT, while the submission packet identifies ACD-1.4 as the target and FROZEN.md says that ACD-1.6 is currently applied. A delta must not cross that boundary silently.

The current input identity recorded for a future re-measurement is:

<!-- MEASUREMENT-CONTEXT
status: CONTEXT-ONLY (not a replacement baseline)
source-commit: 16b9971caf906ba5f0b03176ef7ec6d70f1f1d41
target-version: ACD-1.4
target-path: LICENSES/ACD-1.4.txt
target-blob: 1b7d6e8d94283ff2002d86813c6dea6029724213
target-pointer: LICENSES/ACD-1.4-DRAFT.txt
target-pointer-blob: ba4e6cbd3c778e8db1ed4d0abb135779c8bda6a0
clarity-trial: LICENSES/ACD-1.4-THIRD-CLARITY-TRIAL.md
clarity-trial-blob: d723d3bf6fa93c0aed6e33db4125dfad0c0f444a
counsel-questions-blob: 6391bdd155cc9fad3003ad173d42d1cf3fb60267
practitioner-questions-blob: f96705cddc5ea14a2a6213b5d88253967358c965
errata-1-blob: b5680f6ee1ced7523734feab4eb86c70f49a1a4b
errata-2-blob: 772a626f262ac7bd3f1077d0f9f6c4580a349c20
jurisdictions-blobs: ACD-1.0.jurisdictions.md=a45b23ce15c52cfc513fc1dbc3a2d66fa7c32527; ACD-1.0.jurisdictions-2.md=aaf8ca9693b8e4d6e146cd0bfa2afbfab8901bd0; ACD-1.0.jurisdictions-3.md=3a1855b870898db639d6a45e32d37a3007c04289; ACD-1.0.jurisdictions-sources.md=986c33af052b46b052b062bfc4a608196c44337f; ACD-1.0.jurisdictions-sources-2.md=c121f8fba50d272339ec098dfcaacafb53bae083
measured-at: 2026-12-30
-->

Replay requirements:

1. Before comparing counts, verify the target version, source commit, and every input identity. If any differs, label the result a new measurement and do not call it a change from the 2026-11-16 baseline.
2. A lower Q/P/J/E count is not a legal conclusion. Report the changed keys, the source text or authority that narrowed each question, and the unresolved remainder together.
3. A baseline created without these identities remains historical; this block does not retroactively certify it. Re-pin only after a human decision records the exact target and inputs.
4. The repository-applied ACD-1.6 and the ACD-1.4 submission target are separate contexts. A result from one cannot be presented as a result for the other.

This gate makes a numerical improvement falsifiable without claiming that the number itself proves legal certainty or OSI approval.
