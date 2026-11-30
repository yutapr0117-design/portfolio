---
file: .github/scripts/measure_list_verbosity.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/ACD-1.0.review-corpus.md §1.85 (測定結果) / LICENSES/rounds/2026-09-15-offlist-nick-vidal-round3.txt (問いの出所) / LICENSES/ACD-OSI-BOTTLENECKS-EXTERNAL.md B14
---

# .github/scripts/measure_list_verbosity.py

## What

**我々が OSI の 2 つのメーリングリストへ送ったメールの長さと密度を、同じ窓の他の参加者と
比べる道具。** 公開アーカイブを月単位で取得し、1 通ずつ測って分布・パーセンタイル・
参加者別の総量順位を出す。**Check ではない**（外部取得が要る）。

## Why

**2026-09-15、OSI の moderator が steward へ直接この測定を求めた** ——
自分のメールの**長さと密度**を、人間が両リストへ送ったメールと比べるように、という求めである（私信なので要約）。

**測れる問いに散文で答えるのは、入口ページが掲げる *check us* に反する。** だから道具を置いて、
**誰でも同じ数を出せる**ようにした。結果は `review-corpus.md` §1.85。

## How

**測定対象は全投稿ではない。** 既存の条件は、prose が 5 語未満、かつ delivered が 20 語未満の通を
除くもの。短文にも正当な投稿が含まれ得るので、除外前に認識した `parsed messages`、残る
`eligible messages`、`excluded short messages` と閾値を出す。中央値・百分位・参加者の順位・
投稿数と prose 語数の割合は、すべて eligible messages の中での値である。
これは長さによる選択を含む比較であり、全投稿の分布や全参加者の順位へ読み替えない。

**長さを 2 つに分けて数えるのが要点である。**

| 指標 | 何を数えるか | 何の問いに答えるか |
| :-- | :-- | :-- |
| **delivered** | 受け手の inbox に届いた本文全体（貼り付けた条文・引用を含む）| **時間と注意を消費するのはこちら** |
| **prose** | その人が新しく書いた散文だけ（引用行 `>`・署名・フッタ・MIME の次パート以降を除く）| **「長い文章を書く人か」を見るのはこちら** |

**片方だけで語ると、有利にも不利にも見せられる。** 実例: 2026-08-26 の ACD 投稿は
**delivered 5,778 語 / prose 867 語**（条文を本文へ貼り付けたため）。**どちらも真だが、
答える問いが違う。**

密度の代理指標は **1 文あたりの語数**と **1 段落あたりの語数**。
**短い文・短い段落は読みやすさの側**なので、**「長い」と「密である」は別に測る**。

steward の From 行は pipermail が日本語表示名を RFC 2047 で符号化するため、
**素の綴りと符号化後の両方**を見る（片方だけだと自分の投稿を 3 通見落とす）。

```
python3 .github/scripts/measure_list_verbosity.py --fetch
python3 .github/scripts/measure_list_verbosity.py --months 2026-June,2026-July
python3 .github/scripts/measure_list_verbosity.py --self-test
```

## Constraints

- **実測は CI には入れない（意図的）。** 公開アーカイブの取得が要り、CLAUDE.md §7 が「自動監視は CI に
  入れない」と定めている。`verify_dossier_quotations.py` / `measure_clause_clarity.py` と同じ扱い。
- `--self-test` だけを既存 Check 489 に接続する。一時 mbox の 10 対照で閾値の AND と境界、両側の除外、
  対象 0、CLI の分母表示、既存の数値と list 返却の互換性を確認する。実 cache や通信は使わない。
- `measure(months)` の返り値は従来の対象行の list。任意の `counts=` 辞書へ parsed / eligible / excluded_short
  を返す。parsed は既存の From 読取で認識した通数であり、取得窓の完全性や差出人同定を保証する数ではない。
- **窓を変えたら結果も変わる。** 既定は 2026-07〜09 で、§1.85 の数はその窓のものである。
  **別の窓の数を §1.85 の数として引かないこと。**
- **比較は弁明ではない。** 「他にも長い人がいる」は、我々が短くする理由を消さない
  （§1.85 の「この節が establish しないこと」）。

## Change impact

- 2026-11-30 は対象の選び方と計算を変えず、無表示だった短文除外と分母を明示した。
  §1.85 の歴史的な原数値を再集計せず保存し、記録されていない除外前の件数を推定しない。
- 指標の定義（delivered / prose の切り方、密度の代理指標）を変えたら、
  **`review-corpus.md` §1.85 の表も同じ commit で測り直す。** 数字だけ動かして定義を据え置くと、
  `measure_clause_clarity.py` が直した当の欠陥（**方法が記録されていない数字**）を作り直すことになる。

## Audience-specific notes

- **AI（実装者）**: **数字を出す前に定義を書け。** そして **2 つの長さを必ず併記せよ** ——
  片方だけを出すのは、この道具が防ぐために在る失敗そのものである。
- **監査人**: 再現できる。取得元は pipermail の月次 mbox、切り分けは docstring の表のとおり。
- **第三者**: アーカイブは公開されている。同じコマンドで同じ数が出る。
