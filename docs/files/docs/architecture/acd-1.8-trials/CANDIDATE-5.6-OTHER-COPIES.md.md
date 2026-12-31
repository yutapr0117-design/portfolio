---
file: docs/architecture/acd-1.8-trials/CANDIDATE-5.6-OTHER-COPIES.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-30
canonical-ref: docs/architecture/acd-1.8-trials/CANDIDATE-5.6-OTHER-COPIES.md / docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
---

# docs/architecture/acd-1.8-trials/CANDIDATE-5.6-OTHER-COPIES.md

## What

献呈者の有料の役務の契約が、顧客がよそで得た Work の写しまで縛れる読みを、1.8 草案の 5.6 に 1 文を足して閉じる候補。割れ、候補の字、契約の行ごとの結果、6 回の反例、逆側、票の問いを並べる。採った字ではない。

末尾に、議題 212 の後も過去の再配布を資格の判定に使えるかを問う例と、5.6 への 23 語の追案、開示だけで受ける案を置いた。

## Why

5.5(b) は役務の条件を 5.1 の約束から外し、5.5(b) と 5.6 が戻すのは役務が渡す写しと献呈者の素材の中の写しだけである。売ることと競合の禁止は、定義の 1 項と 6 項を見る審査者が最初に探す制限で、開示にもこの場面が無かった。

## How

Claude Duet が書いた。1.8 草案の字だけを別の読み手に渡して定義の 10 項に当て、出た割れに候補を作り、`measure_trial.py --edits` で測り、版ごとに別の読み手 1 体に反例を挙げさせた。

追案は OpenAI Codex（ChatGPT、AI 生成）が議題 212 の反映先で照合した。役務の開設日より前の再配布だけを変えて、同じ日に取得を申し込む二人を比較する。

## Constraints

草案の字は本文の役だけが変える。採否は 5 人の票が決める。候補の字の部品は反例を受けたが、この組み合わせのままの字は誰も読んでいない。法律家は見ていない。

## Change impact

この file を変えても草案も開示も動かない。採るなら `CHANGES-FROM-1.7.md` に行を足し、開示の 39 項の言い換えを当て直す。

追案は議題 212 を反映した 5.6 にだけ使う。採るなら変更の一覧と開示 39 項に、献呈者が配布歴による選別に使えなくなる例外を記す。

## Audience-specific notes

- 審査者: 未確定の作業場。
- 実装者: 退けた 5 つの形を試し直す前に、反例の表を読む。
