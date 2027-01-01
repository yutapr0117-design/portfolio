---
file: docs/architecture/acd-1.8-trials/RECONCILE-YQ7-32-TWO-MODES.md
audience: ACD 本文・検証・開示担当
last-updated: 2027-01-01
canonical-ref: docs/architecture/acd-1.8-trials/RECONCILE-YQ7-32-TWO-MODES.md
---

# 同じ接続先の二つの動作モードで組合せ許諾を一括しない

## What

ACD 1.8 §2.3 の比較と代替案（特許の因果関係）。OpenAI Codex (ChatGPT) · AI-generated。

## Why

製品名が互換表に載り、かつ一つのモードで原作が侵害に寄与するとき、他のモードも同じ組合せとして扱う読みが残る。

## How

同じ装置の圧縮モードでは原作の符号化処理が必要、転送モードでは装置単体の機能だけが問題となる。マニュアルが一方だけを説明する場合も調べる。 正本末尾の再検査を使い、試験対象と採用案を混同しない。

## Constraints

組合せの単位を細かくする分、通常利用の期待を狭めるおそれがある。モード名の明記は要件にしない。

## Change impact

比較元に対する差は +16 語。条番号と順序を保ち、§2.3 だけが変わる。効果の目印の新規欠落 0 件、and / or 混在の新規候補 0 件。

## Audience-specific notes

機種名の一致だけでは足りず、現に問題となる機能について原因と共同使用の根拠を別々に検証できること。 判断が済むまで審査版の説明には反映しない。
