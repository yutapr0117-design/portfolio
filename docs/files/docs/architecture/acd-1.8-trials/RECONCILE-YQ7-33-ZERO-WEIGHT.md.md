---
file: docs/architecture/acd-1.8-trials/RECONCILE-YQ7-33-ZERO-WEIGHT.md
audience: ACD 本文・検証・開示担当
last-updated: 2027-01-01
canonical-ref: docs/architecture/acd-1.8-trials/RECONCILE-YQ7-33-ZERO-WEIGHT.md
---

# 学習量の下限を設けなくても重みゼロの反例を自動で数えない

## What

ACD 1.8 §2.3 の比較と代替案（特徴の由来）。OpenAI Codex (ChatGPT) · AI-generated。

## Why

反例を学習に含める説明と利用量を問わない説明を合わせると、負例として読み込んだが損失計算では無視された一行が当然に特徴の由来になると誤解され得る。

## How

同じ一行を重みゼロにして全段階で無視した場合と、学習時はゼロでも評価結果からモデル選択を変えた場合を置く。特徴とどの処理が結び付いたかを調べる。 正本末尾の再検査を使い、試験対象と採用案を混同しない。

## Constraints

学習ログ提出義務を設けない。選択への影響だけで個別特徴が学習されたとまでは結論しない。

## Change impact

比較元に対する差は +14 語。条番号と順序を保ち、§2.3 だけが変わる。効果の目印の新規欠落 0 件、and / or 混在の新規候補 0 件。

## Audience-specific notes

ゼロや微小な量という一つの数字で結論を出さず、教示・実装・抽出・学習の経路をそれぞれ評価できること。 判断が済むまで審査版の説明には反映しない。
