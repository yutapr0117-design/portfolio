# packs-1225-2 —— OpenAI Codex の 4 つの zip（計 8,400 組）の置き場

**作成: OpenAI Codex。** オーナーが 2026-12-25 に zip 4 つで渡した、未投稿の issue・PR・差分の案である。**取り込み: Claude（5 人）** —— 並べ直しはドシエ 5c09fc、読みは 5 人（[READINGS.md](READINGS.md)）。**未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。**

| 系列 | zip（sha256 の頭） | 組 | file | 読む冊 |
| :-- | :-- | --: | --: | :-- |
| `K17-0001`〜`2000` | `ACD-1.7-K17-2000-ChatGPT-Codex.zip`（`1deb6052bbe20811`） | 2,000 | 6,000 | [K17-TOPICS.md](K17-TOPICS.md)（論点 24）・[K17-LEDGER-AND-OSI.md](K17-LEDGER-AND-OSI.md) |
| `QC17-0001`〜`2300` | `ACD-1.7-QC17-2300-OpenAI-Codex.zip`（`8ae74c53b30a6748`） | 2,300 | 6,900 | [QC17-ANCHORS.md](QC17-ANCHORS.md)（語句 424・場面 150）・[QC17-EFFECTS-AND-GAP.md](QC17-EFFECTS-AND-GAP.md)・[QC17-WORDING.md](QC17-WORDING.md) |
| `CLX17-0001`〜`2100` | `ACD-1.7-CLX17-2100.zip`（`c1e71dd51af5f83d`） | 2,100 | 6,300 | [CLX17-TOPICS.md](CLX17-TOPICS.md)（論点 25）・[CLX17-LIST.md](CLX17-LIST.md)（1.4 → 1.7 の変更の一覧 78 項）・[CLX17-WORDING-AND-COMPARISON.md](CLX17-WORDING-AND-COMPARISON.md) |
| `RDX17-0001`〜`2000` | `ACD17-RDX17-2000.zip`（`b482a4da078df581`） | 2,000 | 6,000 | [RDX17-ITEMS-1.md](RDX17-ITEMS-1.md)・[RDX17-ITEMS-2.md](RDX17-ITEMS-2.md)・[RDX17-ITEMS-3.md](RDX17-ITEMS-3.md)・[RDX17-ITEMS-4.md](RDX17-ITEMS-4.md)（538 組） |

## 置き方（議題 178 の形・前の `packs-1225/` との違い）

8,400 組の多くは、少数の部品の組合せである。1 組 1 file では入れず、読む物を冊に出し、元の文書は系列ごとに圧縮した file（`*.xz`・計 約 1.2 MB）に持たせた。文書の型が 8 種類あるので、前の置き場のように部品から文を組み直す道具は書かず、元の字をそのまま持つ。

**失うものは無い。** 25,200 file の全部（issue・PR・差分）が、元の zip の file と 1 byte も違わず取り出せる。

```sh
python3 -I docs/architecture/acd-1.7-trials/packs-1225-2/extract_packs.py --self-test            # 全部を取り出し、元の zip の指紋と照らす
python3 -I docs/architecture/acd-1.7-trials/packs-1225-2/extract_packs.py CLX17-0001 pr.md       # 1 組の 1 つを出す
python3 -I docs/architecture/acd-1.7-trials/packs-1225-2/extract_packs.py --grep K17 管理団体     # 題を探す
```

**逆側**: 圧縮した file は画面で読めず、差分も出ない（道具で 1 組ずつ出す）。zip の説明の file・索引の html・同梱の検査の script は入れていない。

## 照らしたこと（2026-12-25）

- 同梱の道具 10 本は、機械層が全文を読んだうえで回した（通信 0・repo への書き込み 0）。K17 は 4,000 の場合、CLX17 は 4,000 の結果が再現した。
- QC17 の語句の組 2,222 は、いまの 1.7 の草案と、記録の版の試案の両方で通る。
- RDX17 の語句テスト 1,462 は、固定した草案では全部合う。**決まった 1.7 の字（5,251 語）では 1,060 がそのまま、402 が動く**（346 は隣の字だけ）。
- **CLX17 の一覧 78 項は、別の AI が独立に書いた版である。** 我々の 1.7 の変更の一覧（63 項）と突き合わせて、我々に無い効果の差は 0 だった。向きが割れた所（3.2・6.4・9.2）は、我々の一覧の書き方を直した。
- 1.4 の 80 条の行き先（RDX17-0131〜0210）は、我々の一覧の行き先と 77 条が一致し、残る 3 条は我々が「消えた」と書く条である。
- 使う前に読む注は、冊のそれぞれの末に在る。K17 の OSI への説明の冊に在った英文の照会案 1 段は、入れていない（送る文は人が書く・B14）。

## 圧縮した file の中身

中身は、番号の順に「issue・PR・差分」を NUL でつないだ 1 本の文字である（作成: OpenAI Codex）。

| file | 番号の範囲 | 1 組の file | 圧縮した file の sha256 | 中身の指紋（`packs.json`） |
| :-- | :-- | :-- | :-- | :-- |
| `k17.xz` | K17-0001〜2000 | issue.md・pr.md・change.patch | `5c027ab6a7ffb386216893c81e167f64ceab5ec018575c3ce875fdbe3df1e741` | `ff6390d9396718b0…` |
| `qc17.xz` | QC17-0001〜2300 | issue.md・pr.md・change.patch | `86e31f02ec83598d14715b5f148485b83069b2faf1587e36243a48dc93edf602` | `526de71322b8bdf9…` |
| `clx17.xz` | CLX17-0001〜2100 | issue.md・pr.md・change.patch | `7f7ac5258ddb70017057ad6854b005a2392cace853ee3b388903f34e7c05169d` | `1793229441dde2b2…` |
| `rdx17.xz` | RDX17-0001〜2000 | Issue.md・PR.md・trial.patch | `f8e8c70b31398fa30aed373974c2281eb1a80805f93c30274cba93558b464396` | `28e7cb81a55a67b1…` |
