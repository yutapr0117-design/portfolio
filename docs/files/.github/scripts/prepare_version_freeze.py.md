---
file: .github/scripts/prepare_version_freeze.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: LICENSES/ACD-1.1-CHANGELIST.md (§0.13 確定の手順) / LICENSES/SUBMISSION-MATERIALS.md (§0 申請の日の手順) / LICENSES/ACD-1.4-CHANGELIST.md (記述子の下書き)
---

# .github/scripts/prepare_version_freeze.py

## What

**作業中の草案を確定する機械的な作業を 1 回で行う手動の道具。** 確定本文、草案の pointer、次の草案と CHANGELIST、記述子、FREEZE-DATA、mirror、適用する面の版、binary の権利表示、SPDX XML を作る。

## Why

確定の日の手作業は約 50 file に及ぶ。2026-11-06 に使い捨ての worktree で 1.4 を確定して測ると、手作業の誤りの多くが無音だった。手順は予行の一時領域にしか無く、session が終わると消えるので、リポジトリへ移した（日次取得が session の終了で止まったのと同じ形を避ける）。

## How

```sh
python3 .github/scripts/prepare_version_freeze.py --date 2026-11-13
```

走ったあと新しい file を明示パスで `git add` し、consistency の RED を順に直す。RED がそのまま残りの作業の一覧である。

修正箇所を導く consistency は、終了コードと最後の集計の両方で完了を確かめる。確定直後に予定された RED は扱うが、途中終了や空の出力を「直す箇所なし」と扱わない。Check 504b が、完了した成功・予定された RED・途中終了などの合成対照を実行する。

道具は、機械で決まるものも片付ける。凍結件数と検証コマンドの期待値（REVIEWERS / errata / AS-OF の「Text frozen」の行）、入口の「ドシエ全体は N 語・本文の M 倍」とその測定日（Check 472m が 10% の幅で照合する。確定で増える file で約 1 万語増える）、質問票の基準の版と *the 1.4 draft* の語、「いまの作業場」の行（Check 468k / 468t が名指す）、digest、`STATUS.md`、予算表である。2026-11-07 の予行で残った RED は次の 2 種だった。

| RED | 直し方 |
| :-- | :-- |
| Check 444m | 適用していない版を「適用している」と述べる行。文を読んで直す |
| Check 362 | 444m を直すと解ける |
| Check 311 | `--date` が **UTC の**今日より先のときに出る（sitemap の lastmod が CI の UTC の日付から見て未来になる）。JST の 0:00〜9:00 に JST の今日で確定すると出る（2026-11-23 の 1.4 の確定で踏んだ）。UTC の日付が追いつけば、failed job の rerun で消える。道具はこの場合に NOTE を出す |

2026-11-08 の予行では、Check 496 の mutation が草案の版で CHANGELIST を引いていて、確定すると空の次版を指して 362 に加わった。表の在る 1.4 の記録へ固定して直した。週次の予行は 362 が名指す mutation も見る。

RED にならないものが 1 つある。質問票の問 2 と問 5 は 1.3 の文のあとに 1.4 の差を述べる順なので、`ACD-1.4-CHANGELIST.md` の切り替えの表に従って順を入れ替える。

提出対象を切り替える前に、読む行を一覧で出す。何も書き換えない。

```sh
python3 .github/scripts/prepare_version_freeze.py --report 1.4
```

一覧は 4 種類である。番号が残って別の条になる行（Check 472 は無くなった条しか見ないので、ここは黙って通る）、`submission.md` の §A が前の版を述べる行、日付つきの実測、版を決め打ちした検証コマンド。送る本文が述べる版は Check 472o が RED で止める。上の段は全部読み、下の段は前の版と名指していない行だけ読む。範囲は `measure_clause_overlap.py` の `_OUTWARD` から導出する。

申請の日に `submission.md` の `SUBMISSION-TARGET` を切り替えると、Check 472 / 472f / 472h が版に紐づく欄を名指す。2026-11-07 の予行では、欄を直すと Check はすべて満たせた（満たせない Check は無かった）。Check が止めない行は上の `--report` で読む。

`--report` の「{版} 草案は … と述べる」の段（2026-11-16）は、その版だけを名乗る文が、その版の本文に無い語（試作で外した語）を引いている行を出す。errata・against と、版を名に持つ作業の文書、ほかの版も名乗る文は除く。測った値: main で 1 件（clause-reference の経緯の文・正しい）、T77 の枝で +2 件（§1.453 と submission-osd の OSD 5 の行・本物）。Check にしなかった理由は `check-repository-consistency-map.md` §2.9。

提出のゲート6cは差集合を数える前に、候補・読了の各2分冊と現行census定義の指紋を検証する。欠落・不正な行・空の母数では停止する。一覧を読めなかった状態を未読0として扱わない。検証はCheck 498(h2)と共有する。

## Constraints

段6bの待期は草案冒頭の投稿記録のうち最新の日から数える。記録の順序では選ばない。最新の記録の節だけからURLや拒否記録を読み、別の投稿の証拠を借りない。日付が欠ける・実在しない記録や、同じ最新の日に根拠の節が複数ある状態は止める。10個の合成対照をCheck 453cが実行する。

- `--date` は実在する `YYYY-MM-DD` に限り、暦にない日付はファイルを書き始める前に拒否する。
- `REUSE.toml` の THE APPLIED VERSION は修正経緯の記録で、適用する版を上げてもその過去の版を置換しない。
  `statusAtFixing` は新版の確定日を使い、旧版の承認・登録・法的レビューを新版の事実として引き継がない。
  外部の状態は新版ごとに確認する。`python3 -m doctest .github/scripts/prepare_version_freeze.py` で日付と歴史記録の対照を実行できる。
`errata_closures(only=...)` の総件数・閉鎖・未解決・節ごとの数は、すべて同じ指定集合から導く。凍結済みの説明を当時の集合で同期するとき、全時点の総件数を混ぜない。

- `--date` は実在する暦日の `YYYY-MM-DD` だけを受け取り、入力が違えば repository の読取りや最初の書込みより前に終了コード2で止まる。非閏年の2月29日、存在しない月日、基本形式や週日形式も受け付けない。有効な日付がUTCの今日より先の場合の既存NOTEは維持する。

outOfScope の1.5への条番号移行は `_lib_freeze_scope` が what の内容で対応させる。4種類を一度ずつ持つことを確認し、配列の並べ替えで指す条を変えない。

段6cの今月cache欠落を免除する404観測は、新しい成功観測より前へ遡って採用しない。取得成功のhashを記録済みなら、古い404が3日以内でもcacheへ反映してcensusを回し直す。後続の取得失敗だけでは、それ以前の有効期間内の404観測を書き換えない。

cacheの判定日は、明示 `today` が無ければ取得側 `fetch_osi_watch.JST` と同じJST。mtimeから取得日への変換もJSTで行い、日別 `summary.json` の最新観測を実行環境の日付で取り落とさない。明示 `today` の値は保持する。月初3日の猶予・3日以内の窓・新しい成功の優先は変えない。これは内部の取得記録の基準であり、サーバーの月境界をJSTと保証するものではない。Check 498(h2) の20時計条件が照合する。

- **判断はしない。** 文を読む書き換え（Check 444m）と、`measure_descriptor_carryover.py` が出す条の読み直しは人が行う。
- 新版は既存の凍結版より新しく、本文・記述子・XML・次版の草案・変更一覧・mirror の出力先が未使用である必要がある。実ファイルが消えていても FREEZE-DATA に固定済みの出力は拒否する。既存の出力、ディレクトリ、壊れた symlink も上書きしない。
- FREEZE-DATA は閉じた表が1つで、空でなく、行の形式・パスの一意性・既存ファイルの全文 SHA が一致する必要がある。新版の pin は確認した表の中へ追記する。
- 書込み前に未解決事項の節、変更記録、記述子の変換、適用版の履歴、更新対象のテキストと mirror の雛形を読む。入力不足で途中の凍結物を残さないための事前検証であり、書込み開始後の I/O エラーや子プロセスの失敗からの全体ロールバックは行わない。
- **作業ツリーを書き換える。** LICENSE と llms 系は版を置換し、版を述べる行の適用の日付も直す（Check 444l が照合する）。過去の経緯を述べる文まで変わることがある。commit の前に差分を読み、`ACD-1.1-CHANGELIST.md` §0.13「改名は一括置換しない」に従って直す。
- AIO 層の編集は `aio-guardian` を通し、`update_aio_digests.py` を回す。
- 凍結本文の 1 行目と状態の文は §0.13 の型に従う。Check 490 が照合する。生成するヘッダの条番号はその確定版を指す。1.5 のように番号を組み替えた版でも、前版と同じ条番号体系だとは宣言しない。

`rehearse_version_freeze.py` が週次でこの道具を確定まで回す。残る RED の一覧を変えたら、同じ file の `EXPECTED` も合わせる。

拒否の道の段 6b は `submission_gate.rejection_problems` と共通で、stub の実在と在庫、未来でない拒否日、拒否以後の一意の `proceed` 決定を確かめる。凍結前と凍結済み版の提出前で、根拠の要件を変えない。

## Change impact

§0.13 の型を変えたら `frozen_header` を合わせる。記述子の形を変えたら `descriptor` を合わせる。schema 2 から作る次版も `statusAtFixing.date` を今回の確定日にし、旧版の条番号を含む説明文を持ち越さない。外部の承認・掲載・法的レビューの状態は次版へ推定して引き継がず、前版で真になっていれば状態の確認を求めて止まる。

## Audience-specific notes

- **AI**: 確定は申請の数日前で、行動規範の改定の取り込みのあとである（`OSI-APPROVAL-PLAN.md` §3.8）。使い捨ての worktree で先に回してよい。
- **監査人**: 2026-11-06 の予行で、走ったあとの RED は人の判断が要る面と派生値に絞られ、Check 490 は通った。

確定の日に冒頭の一覧を CHANGELIST の付録へ逐語で移すとき、CHANGELIST に `<!-- APPENDIX-NOTE: … -->` があれば、その文を付録の見出しの直下に置く（2026-11-16・portfolio-30 の案）。冒頭の一覧の形が草案の途中で変わったとき（1.4 では 11-16 に理由の句を外した・bd5d71e3）に、前の形の在りかを指す。文は版ごとに CHANGELIST が持ち、道具は版を決め打ちしない。
