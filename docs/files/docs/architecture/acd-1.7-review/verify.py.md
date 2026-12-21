---
file: docs/architecture/acd-1.7-review/verify.py
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/verify.py

## What

ACD 1.7 審査用の異論と根拠を再検証するコマンド。外部依存とネットワークアクセスはない。

## Why

1.4 の条番号を多く含む異論表を次版へ持ち越す際、出典の更新と条文の根拠消失を別々に検出する。

## How (usage)

リポジトリのルートで標準の Python 3 を使う。単独の検査は末尾にケースのパスを指定する。全件がそろった後は 2 行目で網羅性を調べる。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --self-test
python3 docs/architecture/acd-1.7-review/verify.py --complete --mutate
```

別の候補本文には `--draft <path>` を指定する。入力は ACD と同じ条番号・見出し・終端を持つテキスト。新旧の同義性は人が判断する。

## Constraints

法的効力や採否は判定しない。本文・記録から引用した語句の所在と異論表の行の一致を検査する。新しい行を自動で解決済みにしない。

## Change impact

対象条と台帳の版やケースの書式を動かす場合は、単独と全件の両モードで再試験する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

エラーの条番号と、各事例の反例を並べて検討する。

### For third parties

機械検査の合格は OSI の判断や独立した法律家のレビューを意味しない。
