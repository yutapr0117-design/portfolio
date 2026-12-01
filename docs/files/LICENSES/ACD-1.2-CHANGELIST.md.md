---
file: LICENSES/ACD-1.2-CHANGELIST.md
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-09-28
canonical-ref: LICENSES/ACD-1.2.txt / LICENSES/ACD-1.1.txt / LICENSES/ACD-1.1-CHANGELIST.md / LICENSES/ACD-1.0.errata.md
---

# LICENSES/ACD-1.2-CHANGELIST.md

## What

ACD-1.2 の変更記録。起草中に候補を集約し、2026-10-17 の凍結時に確定した。草案ヘッダに載せていた変更一覧はこの記録の末尾にある。

## Why

**議論に付したテキストが動くと、その議論は何についてのものでもなくなる。**
1.1 を凍結して改善を別 file へ移したので、**その改善の行き先も別 file になる。**
1.0 → 1.1 の記録は `ACD-1.1-CHANGELIST.md` に残り、**動かさない。**

**集約点を 1 つにする理由は具体的である** —— 1.1 のときは入力が 4 か所以上に散っており、
**議論が終わってから 4 か所を回って集める手順は必ず落とす**（`ACD-1.1-CHANGELIST.md` の教訓）。

## How

- **入力は 3 系統**（届いた議論 / 我々の掃引 / 外から届いた測り方）で、本文の表に行き先が書いてある
- 1.2 の起草時には変更を表と草案ヘッダの双方に記録した。凍結後の `ACD-1.2-DRAFT.txt` は確定本文への案内で、当時のヘッダはこの変更記録の付録で確認できる。
- **草案が自分で持ち込んだ欠陥は `ACD-1.1-SELF-AUDIT.md` へ**（版ではなく**我々の掃引**の登録簿）

## Constraints

- **`ACD-1.0.txt` / `ACD-1.1.txt` とその記述子は編集しない**（Check 453 が sha256 で止める）
- Check 459 が索引（`LICENSES/README.md`）からの到達性を、Check 461c が `last-updated` を強制

## Change impact

審査時に 1.2 の差分を検算するには、この表と付録を [1.1](../../../LICENSES/ACD-1.1.txt)・[1.2](../../../LICENSES/ACD-1.2.txt) の確定本文に照合する。

## Audience-specific notes

- **審査者**: この資料は 1.1 から 1.2 への変更を記録する。現在の提出候補は [申請資料の SUBMISSION-TARGET](../../../LICENSES/ACD-1.0.submission.md) で確認できる。
- **後任 AI**: 作成直後（2026-09-17）は空が正しい状態だったが、いまは 1.2 草案で閉じた errata と次版候補が載っている（2026-09-28 訂正: 旧文は現在形で「空が正しい状態である」と述べていた）
