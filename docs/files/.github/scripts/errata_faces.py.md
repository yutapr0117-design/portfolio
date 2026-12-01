---
file: .github/scripts/errata_faces.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/ACD-1.0.errata.md (errata の一次記録) / .github/scripts/sync_stated_counts.py (件数の同期)
---

# .github/scripts/errata_faces.py

## What

errata を 1 件足した (または状態を変えた) ときに、consistency を 1 回回して、その E 番号を名指す誤りと errata の件数の誤りだけを、面ごとに「どこに・何を・誰が (道具か人か)」の形で並べる。何も書き換えない (`--apply-counts` で件数だけ `sync_stated_counts.py --apply` に揃えさせる)。

## Why

2026-11-23 に 5e が E87 を足したとき、Check 464・468 (Still open)・460 (v) と件数・469・498 (a) / (j) が別々の面を求め、読み分けに往復が要った。

## How (usage)

```sh
python3 .github/scripts/errata_faces.py E88
python3 .github/scripts/errata_faces.py E88 --apply-counts
```

## Constraints

- E番号一つと任意の --apply-counts だけを受ける。未知オプション・余分な位置引数を、同期やconsistencyの子プロセスを起動する前に exit 2 で拒否する。

errata の行 (`ACD-1.0.errata.md` の表) は先に人が書く。処置の文 (草案冒頭の Still open・errata 冒頭の英文・確定した版の CHANGELIST の英文) は判断なので、場所と形だけを示す。面の印は誤りの文の語に依るので、Check の文言を変えたら FACES を直す (当たらない誤りは `[?]` として全文を出す)。

件数同期が失敗した場合は consistency へ進まず STOP (exit 2)。consistency は exit 0 の合格報告、または exit 1 の不合格報告を完了した場合だけ読む。報告の申告件数と末尾の `::error::` / `::warning::` の件数も照合し、末尾だけに載る診断も対象を抽出する。起動失敗・異常終了・報告の欠落を「求められる面なし」に変えず、診断を表示して停止する。正常に完了した検査で別の E 番号の問題だけがある場合は、この E 番号の面はないと返す。

## Change impact

面を足す Check ができたら FACES に行を足す。

## Audience-specific notes

- **本文担当**: 「Still open in this draft:」の句は本文担当が書く。
