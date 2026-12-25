---
file: docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-24
canonical-ref: docs/architecture/acd-1.7-trials/README.md / LICENSES/ACD-1.6-DRAFT.txt (元の草案) / LICENSES/ACD-1.6-GATE.md (GATE-PIN の body-sha256)
---

# docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md

## What

1.6 草案に、議題 141 の動議の 79 組を全部当てた形の本文の写し（5,251 語・55 条）。草案でも候補でもない（議題 157）。採る組は議題 141 で 2026-12-25 に決まった。

## Why

オーナーの依頼（2026-12-24）は、来た issue と PR の全部の集大成としての 1.7 の試案だった。採った組が本文のどこをどう変えるかを、1 か所で読めるようにする。1.7 草案そのものは、1.6 の確定の後に開く（議題 136）。

## How

本文の役の道具（`27-adopt-17.py`・repo の外）を、main の 1.6 草案に、G1〜G4 の一覧で当てた出力を、fence の中にそのまま置いた。頭の段に、元の body-sha256・当てた組・語数・道具と日付を書いた。

## Constraints

ライセンスの本文ではない。何にも適用しない。`LICENSES/` の版の本文を見る Check の対象に入らない名にしてある（`ACD-` で始めない・.txt でない）。外向きの入口から指さない。門の読み手に渡さない。手で直さない —— 動議が動いたら、道具で作り直す。

## Change impact

この file を変えても、凍結した版・1.6 草案・GATE-PIN は動かない。集大成の索引が、この file の語数と sha を引く。1.7 の作業場を開いたら凍らせる。

## Audience-specific notes

- 実装者: 作り直すときは、頭の段の sha と語数も同じ commit で書き直す。
- 監査人: fence の中の sha256（空白を畳む）は、頭の段の値と一致する。
