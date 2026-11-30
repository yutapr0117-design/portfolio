---
file: .github/scripts/measure_list_verbosity.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-09-15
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

**アーカイブの展開量・本文・添付・新しく書いた散文を分けて数える。**

| 指標 | 何を数えるか | 何の問いに答えるか |
| :-- | :-- | :-- |
| **delivered** | アーカイブに展開された総量（本文・添付・引用） | アーカイブを読む人が出会う量 |
| **inbox** | `next part` より前の本文（引用を含む） | 読み手の画面に出る本文の量 |
| **attached** | delivered から inbox を引いた、展開された添付・スクラブ通知 | 本文とは別に届いた部分の量 |
| **prose** | その人が新しく書いた散文だけ（引用行 `>`・署名・フッタ・MIME の次パート以降を除く）| **「長い文章を書く人か」を見るのはこちら** |

**片方だけで語ると、有利にも不利にも見せられる。** 実例: 2026-08-26 の ACD 投稿は
**delivered 5,778 語 / inbox 867 語 / prose 867 語**。条文は本文へ貼り付けたのではなく添付されていた（2026-09-17 の訂正・script の docstring と `split_parts()`）。アーカイブの展開量と本文の量は、答える問いが違う。

`next part` が本文の先頭にある添付だけの投稿は、inbox と prose を 0 と数える。区切りの位置 0 を「区切りなし」と取り違えて添付を新しい散文へ足さない。

密度の代理指標は **1 文あたりの語数**と **1 段落あたりの語数**。
**短い文・短い段落は読みやすさの側**なので、**「長い」と「密である」は別に測る**。

steward の From 行は pipermail が日本語表示名を RFC 2047 で符号化するため、
**素の綴りと符号化後の両方**を見る（片方だけだと自分の投稿を 3 通見落とす）。

```
python3 .github/scripts/measure_list_verbosity.py --fetch
python3 .github/scripts/measure_list_verbosity.py --months 2026-June,2026-July
```

## Constraints

- **CI には入れない（意図的）。** 公開アーカイブの取得が要り、CLAUDE.md §7 が「自動監視は CI に
  入れない」と定めている。`verify_dossier_quotations.py` / `measure_clause_clarity.py` と同じ扱い。
- **窓を変えたら結果も変わる。** 既定は 2026-07〜09 で、§1.85 の数はその窓のものである。
  **別の窓の数を §1.85 の数として引かないこと。**
- 指定した各月の両リストのアーカイブをすべて読む。ファイルの欠落・読取失敗・非空なのに From ヘッダを読めない本文は、比較窓が未完了として終了コード 1 にし、比較表を出さない。取得済みで空の月は投稿 0 として扱う。
- **比較は弁明ではない。** 「他にも長い人がいる」は、我々が短くする理由を消さない
  （§1.85 の「この節が establish しないこと」）。

## Change impact

- 指標の定義（delivered / inbox / attached / prose の切り方、密度の代理指標）を変えたら、
  **`review-corpus.md` §1.85 の表も同じ commit で測り直す。** 数字だけ動かして定義を据え置くと、
  `measure_clause_clarity.py` が直した当の欠陥（**方法が記録されていない数字**）を作り直すことになる。

## Audience-specific notes

- **AI（実装者）**: **数字を出す前に定義を書け。** そして **アーカイブ・本文・散文の量を区別して記録する** ——
  片方だけを出すのは、この道具が防ぐために在る失敗そのものである。
- **監査人**: 再現できる。取得元は pipermail の月次 mbox、切り分けは docstring の表のとおり。
- **第三者**: アーカイブは公開されている。同じコマンドで同じ数が出る。
