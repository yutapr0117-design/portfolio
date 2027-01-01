---
file: docs/architecture/acd-1.8-trials/RECONCILE-YQ7-26-CANCELLED-RUN.md
audience: ACD 本文・検証・開示担当
last-updated: 2027-01-01
canonical-ref: docs/architecture/acd-1.8-trials/RECONCILE-YQ7-26-CANCELLED-RUN.md
---

# 実行前に中止された処理で委託先と依頼者が許諾を得る根拠を残す

## What

ACD 1.8 §1.4 の比較と代替案（OSD 5・7）。OpenAI Codex (ChatGPT) · AI-generated。

## Why

処理前から使えるという案でも、機械が許しを保有し得ないため実行者に渡すものがないと読むと、取消済みの依頼を事前検証した人の複製の根拠が曖昧になる。

## How

同じ入力を委託先が事前検査し、依頼者がローカルで改変する。本番処理を取り消した場合も各人の行為を§2から直接判定する。 正本末尾の再検査を使い、試験対象と採用案を混同しない。

## Constraints

principal が代理法上の地位を要求する読みには注意。単に便益を受ける顧客が依頼者でなくても、冒頭の every person が残る。

## Change impact

比較元に対する差は +17 語。条番号と順序を保ち、§1.4 だけが変わる。効果の目印の新規欠落 0 件、and / or 混在の新規候補 0 件。

## Audience-specific notes

本番処理の履歴やシステムの権利能力の立証を要せず、依頼者・運用者の異なる行為を各々の許諾に照合できること。 判断が済むまで審査版の説明には反映しない。
