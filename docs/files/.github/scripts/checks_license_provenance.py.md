---
file: .github/scripts/checks_license_provenance.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-23
canonical-ref: .github/scripts/check_repository_consistency.py (CHECK_SOURCE_FILES と run 呼び出し) / LICENSES/ACD-1.0.submission.md §E.1
---

# .github/scripts/checks_license_provenance.py

## What

来歴の開示 (誰が起草し、誰が方向を決めたか) を見る Check 群: **473** (否定の半分だけで現れない) / **473b** (2026-09-23 に否定された文が現在形で残らない・目的の出所が主要な面に在る) / **473c** (`rounds/` の規約と stub の整合)。

## Why

2026-11-08 の Check の監査で 473 / 473b を強めた結果、元の `checks_license_submission.py` が 914 行になり、Check 52 の advisory 900 を超えた。来歴の開示は他の Check と変数を共有しない塊なので切り出した。

## How (usage)

Check 473b は、折り返した散文を一つの段落として訂正の印を照合する。行単位の判定を先に失敗させない。表の別行・リストの別項目・見出し・引用の境界を越えて印を借りない。`correction_unit_selftest_errors()` は実 Check を一時 corpus へ適用し、Check 489 から正常な是正史と未訂正の言明の両方を検査する。

`check_repository_consistency.py` が `run(_ctx)` で呼ぶ。単体では走らせない。

Check 473dは法源の本文境界かBody-SHA256欄を持つ写しを検査対象とし、ヘッダのhashが一意で形式が正しく、本文と一致することを確かめる。hashの削除・不正化・重複を旧形式として免除しない。両方の印が無い従来の写しは今までどおり母数の外とする。10個の合成対照を同じCheckから実行する。

Check 473b は、主要4面に目的の出所が在ることに加え、旧 `Provenance.` と現行 `Provenance of the drafting.` のラベルで始まる各段落に `aim at/for external approval` が在ることを確かめる。空行・別の箇条書き・見出し・表・引用ブロックの開始・区切り線で段落を分け、引用の折り返しは結び、fenceと段落の外の字下げコード例は対象にしない。1200字の窓で隣の説明を借りたり、長い正しい開示を落としたりしない。26の合成対照を同じCheckで実行する。

英語の目的の定型句 `aim at/for external approval` は、473 の肯定側と 473b の主要面・来歴段落で
共通の `has_external_goal()` に当てる。直前の `not` / `never` / `no longer` / `n't`（曲がった引用符も）
による明示否定を、目的が肯定されている証拠にしない。改行と強調記法を畳んでから読む。
`not only aim …` や、別の文・節の否定は目的の否定へ伝播させない。22 の合成対照を Check 473b 内で毎回実行する。

## Constraints

- **肯定の半分を同じ段落に置く**: 「人間は起草を指示していない」だけを書くと、人間の関与を実際より小さく述べる。方向を人が決めたことを同じ段落に書く
- **免除は欠陥の記録に限る**: 訂正の注一般は免除しない
- ラベルと目的の定型句を検査する範囲であり、来歴の説明の真実性や、自由な言い換えの意味まで判定しない。検査のために実際の来歴を変更しない。

- **局所的な定型句の照合**: 上記の直前の否定だけを扱う。一般の英語・日本語の意味、矛盾する複数の主張のどちらが真か、来歴そのものの真偽は認定しない。段落の範囲や訂正印の規則とは別の検査である。

## Change impact

- 来歴の文の書き方を変えたら、否定の句と肯定の句の一覧をここで見直す

## Audience-specific notes

### For AI agents
- 役割タグ: `check-module`, `license`, `provenance`

### For human engineers (新卒レベル)
- 言い回しの片側だけが残ることを防ぐ Check の例

### For third parties (監査 / 採用 / 研究)
- AI 起草の開示が、人間の関与を過小にも過大にも述べないことの機械強制

- 2026-12-23: **Check 473e（BLOCKING）** を足した。Discourse の受領文（`discourse_posts.py round` が置く）の各投稿の本文が、ヘッダの Raw-SHA256 と一致することを見る。受領文は名の型（`*-osi-discourse-*-observed.txt`）と、頭の `Source: OSI Discourse forum` の和で拾う。読みは `read_round`（newline=""）で、既定の読みだと CRLF が LF に替わって合わなくなる。0 本なら RED。自己検査（`discourse_round_selftest_errors`）は、本物の `round_text` で作った CRLF の受領文と、名を替えて書き換えた受領文を一時の rounds/ に置く。改行の読み・頭の Source での拾い・round_problems の当てを外す mutation を 3 本登録した。
- 2026-12-23（議題 150 の条件）: RED の文に直し方（訂正は分析の側に書く・取り直すなら fetch --refetch → round）を書いた。docstring に、編集された投稿（版 2 以上）は取った日の版の本文で照らすことと、照らす限り（一致するのは取った byte と置いた byte で、正しい投稿かではない・読みの規則を変える PR はその PR の CI で全受領文が照らされる）を書いた。
- 2026-12-23（議題 150 の条件 (c) と任意の点）: 実物の受領文の枠を写した固定の見本 `DISCOURSE_FRAME_SAMPLE` を self-test に置いた（旧い枠を読めなくした PR が名指しで赤くなる）。`discourse_frame_problems` で、頭の Source の posts の一覧・投稿の印・各投稿の URL の /T/N が同じ投稿を指すことを照らす（doctest 3 例・mutation 1 本）。
- 2026-12-23（議題 150 の決定・5 / 0 / 0）: ドシエの条件（取り直しは新しい受領文の名で・古い受領文は消さず書き換えない）と採掘の条件（Raw-SHA256 は本文だけを覆い頭の欄は覆わない・取得の道具の読み方を変える PR は同じ PR で置き直すか 473e の緑を示す・hash を手で書き換えない）を docstring と RED の文に書いた。self-test に空白だけの書き換え（2 行を 1 行に繋ぐ）の例を足した（ドシエの頼み）。
- 2026-12-23（#12868 の続き・本文の任意の点）: `DISCOURSE_FRAME_SAMPLE` を、実物の受領文（2025-03-osi-discourse-comparison-ai-licenses-observed.txt）の隣どうしの 2 投稿（921/3 → 921/4）に替えた。どちらも本文は 1 行で、縮めずに byte のまま写した（sha は実物の頭の値）。2 投稿目は投稿の頭の 7 欄を全部持ち、投稿と投稿の境も 1 つ入る。いまの読み手は頭を丸ごと飛ばすので、欄を落としても赤くならない（mutation は置かない）。docstring に、URL は T/N だけを見て slug は見ないこと（採掘の対照）を書いた。
