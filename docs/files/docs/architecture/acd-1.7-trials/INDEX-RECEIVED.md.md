---
file: docs/architecture/acd-1.7-trials/INDEX-RECEIVED.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-25
canonical-ref: docs/architecture/acd-1.7-trials/README.md / .github/scripts/index_received_items.py / LICENSES/ACD-1.6-CHANGELIST-5.md (議題 157)
---

# docs/architecture/acd-1.7-trials/INDEX-RECEIVED.md

## What

来た issue と PR の全部（数は冊の頭の取得の時刻のもの —— 消化が終わるまで動く）を波に分け、波ごとの数・番号の範囲・束の PR・受けた議題・採否の数を持つ索引。提出する本文の一部ではなく、1.7 草案でもない。

## Why

2026-12-24 のオーナーの依頼（issue と PR の消化を終え、その上で全 issue と全 PR の集大成として 1.7 の草案と試案を作る）と、議題 157（5 / 0 / 0）。来た材料のどれが束で受けられ、どれが試案に入り、どれが入らなかったかを、1 か所で辿れるようにする。

## How

「波ごとの数」の表は `.github/scripts/index_received_items.py` の出力そのまま。束の PR と受けた議題の列は統合、採否の数は本文が書いた。1 件ずつの対応は道具が GitHub から作り直す（冊に置かない）。

## Constraints

消化が終わるまで数は動く。締めるときは `--fetch` で取り直し、表を出し直す。波に入ったことを、採られたことと読まない。

## Change impact

`acd-1.7-trials/README.md` の番号の無い file の行と、道具の分け方の表（`WAVES`）がこの冊と組になる。分け方を変えたら表を出し直す。

## Audience-specific notes

- **AI**: 表の数を手で直さない。道具を回して出し直す。どの波にも入らない番号が出たら、分け方の表に行を足すか、出どころを確かめる。
- **監査人**: 取得の時刻と道具は冊の頭に在る。1 件ずつの一覧は `--items` で出る。
- 2026-12-25（機械層）: 「締めの後」に、オーナーが zip で渡した 3 つ（作成: OpenAI Codex・AX 522 組・XR 978 組・ALT と DUO 1,142 組）の表を足した。zip の組は PR も issue も立たないので、`--delta` の数には束の PR としてしか出ない。作成した AI と取り込んだ人を、列を分けて書く。
