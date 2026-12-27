# packs-1227 —— OpenAI Codex の 8 の zip（計 16,782 組）の置き場

**作成: OpenAI Codex。** オーナーが 2026-12-27 に zip 8 本で渡した、未投稿の issue・PR・差分の案である。オーナーの言葉は「渡したファイルを取り込む時は、どのAIの作成かを明記してね」。**取り込み: Claude（5 人）** —— 並べ直しはドシエ 5c09fc、読みは 5 人（1 回目の 8 つは [READINGS-A.md](READINGS-A.md)）。**未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。**

| 番号 | zip（sha256 の頭） | 組 | file | 読む冊 |
| :-- | :-- | --: | --: | :-- |
| `Q5L17-0001`〜`2070` | `ACD-1.7-Q5L17-2070-ChatGPT-Codex.zip`（`9751a9a2f0079ce4`） | 2,070 | 6,210 | [Q5L17.md](Q5L17.md)（誰の、どの素材が除外されるか: 重点 25） |
| `LAB17-10001`〜`12064` | `ACD17-LAB17-2064.zip`（`5cf18e288c90eebd`） | 2,064 | 6,192 | [LAB17.md](LAB17.md)（実務者への 5 つの問いを、小さな合成の実験で試す） |
| `RELAY17-7301`〜`9320` | `ACD17-RELAY17-2020.zip`（`496d4e31e70c6175`） | 2,020 | 6,060 | [RELAY17.md](RELAY17.md)（仮の場面 20 と、5 つの版の英語の照合） |
| `PAIR17-0001`〜`2416` | `ACD-1.7-PAIR17-2416-OpenAI-Codex.zip`（`3b63dd462fc659f6`） | 2,416 | 7,248 | [PAIR17.md](PAIR17.md)（固定の手順と、並んだ直しの重なり: 優先 21） |
| `FLIP17-0001`〜`2020` | `ACD-1.7-FLIP17-2020-OpenAI-Codex.zip`（`1a488d19fcd0bde6`） | 2,020 | 6,060 | [FLIP17.md](FLIP17.md)（説明の直し 20 と、事実を 1 つ動かす比較） |
| `FLIP17B-0001`〜`2024` | `ACD-1.7-FLIP17-2024-OpenAI-Codex.zip`（`8b39ff820e69fa62`） | 2,024 | 6,072 | [FLIP17B.md](FLIP17B.md)（変更の一覧の疑問 8・説明の例 16） |
| `ATLAS17-0001`〜`2025` | `ACD-1.7-ATLAS17-2025.zip`（`31ffe41b2f881055`） | 2,025 | 6,075 | [ATLAS17.md](ATLAS17.md)（引用と説明の版を確かめる: 優先 25） |
| `PORT27-0001`〜`2143` | `ACD-1.7-PORT27-2143.zip`（`97e8e3ec98c4f37a`） | 2,143 | 6,429 | [PORT27.md](PORT27.md)（版を替える日の、説明と条番号の引き直し: 先頭 28） |

**番号の重なり**: `FLIP17B` は、`FLIP17` と同じ番号を振っていた別の zip である。`LAB17` は元の文書の中では `CQ17R 10001`〜`12064`、`RELAY17` は `CQ17R 7301`〜`9320` と書いてある。どれも、元の文書の中の字は直していない。

## 何の役に立ったか（逆側も）

- **当たった指摘は、我々の冊の直しに入った。** 参考資料が 1.7 草案の特許の道筋を 4 つのうち 2 つしか書いていなかった所（PORT27・ATLAS17）、開示の限りの落ち（FLIP17）、条番号を付け替える道具が旧版の番号まで変える誤り（PORT27）。
- **固定した一覧の誤りは 0 だった**（PAIR17・FLIP17B・Q5L17 を本文が条の字に当てた）。
- **逆側**: 16,782 組の大半は、少数の事実を組み合わせて自動で作った物で、件数は欠陥の数ではない。作った側もそう書いている。同じ指摘が系列をまたいで何度も出る。自動の組は、機械層が道具で全数を回し（自己検査は OK）、読んだのは型の見本だけである。模型が模型を読んだ記録なので、独立の確かめにも数えない。
- **本文の字の案は、どれも採っていない。** 1.7 の字は決まっていたので、1.8 の材料として番号だけを READINGS に残した。

## 置き方（議題 178 の形）

読む物（直しの案・審査への備え・条文の案）は系列ごとの冊に出し、元の文書は系列ごとに圧縮した file（`*.xz`・計 約 1.8 MB）に持たせた。50,346 file の全部（issue・PR・差分）が、元の zip の file と 1 byte も違わず取り出せる。

```sh
python3 -I docs/architecture/acd-1.7-trials/packs-1227/extract_packs.py --self-test          # 全部を取り出し、元の zip の指紋と照らす
python3 -I docs/architecture/acd-1.7-trials/packs-1227/extract_packs.py LAB17-10001 pr.md    # 1 組の 1 つを出す
python3 -I docs/architecture/acd-1.7-trials/packs-1227/extract_packs.py --grep FLIP17 守秘    # 題を探す
```

**入れていない物**: zip の説明の file・索引の html・同梱の検査の script・まとめの差分・一覧の CSV。同梱の script は機械層が全部読んでから回し、結果は READINGS の機械層の節に在る。

## 圧縮した file の中身

| file | 番号 | どの組も持つ file | ほか | file の sha256 | 指紋の頭 |
| :-- | :-- | :-- | --: | :-- | :-- |
| `q5l17.xz` | Q5L17-0001〜2070 | issue.md・pr.md・change.patch | 0 | `7ed55b161a900e71ca4cc417cda4bdcbe93db3b4bbdac9ad9682028365857871` | `030a5f0b866bb5ff…` |
| `lab17.xz` | LAB17-10001〜12064 | issue.md・pr.md・change.patch | 0 | `7c00522074b0afe40596594c415d12618d143c497802f4bfe16c6d131ebbc176` | `efd34b1264d2115f…` |
| `relay17.xz` | RELAY17-7301〜9320 | issue.md・pr.md・change.patch | 0 | `f15c2f599cfc07d50d3a28582b985b6d8f18515ee013888e9387f3bccfb6e5fe` | `4e75a500cde9c89b…` |
| `pair17.xz` | PAIR17-0001〜2416 | Issue.md・PR.md・change.patch | 0 | `6b30e356f1c041b68172285baa33d455553e20dc0f65877b58dbe3229719232a` | `89d2fbf84ad985a5…` |
| `flip17.xz` | FLIP17-0001〜2020 | issue.md・pr.md・change.patch | 0 | `61458e002b9452b42aa7ba12dd129f19c5fc22a4f108b2ef0508e8e95e9ef884` | `c0b06210c477a27c…` |
| `flip17b.xz` | FLIP17B-0001〜2024 | Issue.md・PR.md・change.patch | 0 | `b74e2d4c98920768af7679992702f9fd7a0fffa7015e986822b90f24223e6239` | `8cf359c2b16d309f…` |
| `atlas17.xz` | ATLAS17-0001〜2025 | issue.md・pr.md・change.patch | 0 | `c6f2c7f2905fb3a514bfff9c803b3abf9796c96bf6ee011c8743e9699f0c635d` | `e1d5961b67947ca5…` |
| `port27.xz` | PORT27-0001〜2143 | issue.md・pr.md・change.patch | 0 | `c06f416d2b1abb8de4bd913a0399e24b05a1ca9570a0a7bda5ebe273bd225900` | `5f8b698feb6d3226…` |
