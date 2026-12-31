---
file: .github/scripts/checks_license_entry.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-29
canonical-ref: .github/scripts/checks_license_submission.py (Check 472 の本体) / docs/architecture/check-repository-consistency-map.md (472)
---

# .github/scripts/checks_license_entry.py

## What

審査者が最初に開く入口の面が、原文と提出対象に合うかを見る Check 472 の下位部（472l〜472p）だけを持つ split module。472l = OSI の FAQ として引く文が保存した本文に在る、472m = 入口の短い経路の表の語数、472n = 入口の斜体の引用が原文か確認済みの hash で解決する、472o = 送る材料が述べる版が提出対象、472p = 添付の本文の欄が再現のコマンドの出力と一致。

## Why

`checks_license_references.py` が advisory の 600 行を越えた（678 行）。そちらは「参照は解決する」の 1 つの invariant を持ち、入口の面の下位部は別の面なので分けた。本文は無改変で移した。

## How (usage)

```bash
python3 .github/scripts/check_repository_consistency.py
python3 .github/scripts/checks_license_entry.py --self-test
```

## Constraints

Check 472p は `submission_gate.canonical_attachment_row` で欄の一意性、先頭の source path、行数・語数・SHA-256 の組が一つだけあることを確認し、同じモジュールの自己対照も毎回実行する。再現コマンドの出力が正しくても、別版の欄が字下げして残っていたり、古い値と訂正値が並んでいたりすれば止める。

- 472o の履歴の免除は `sent`・`posted`・`record` などを単語全体として照合し、大小文字を区別しない。`present`・`represents`・`unsent`・`unrecorded` の一部で別の版への現在の主張を免除しない。履歴の語があることは記述の意味の正しさを証明せず、同じ文の読みは人が確かめる。
- `message_version_claims` が材料の版を読み、`message_version_selftest_errors()` の12対照を Check 489 が実行する。正式な提出材料は書き換えない。

- 472o の履歴の免除は `sent`・`posted`・`record` などを単語全体として照合し、大小文字を区別しない。`present`・`represents`・`unsent`・`unrecorded` の一部で別の版への現在の主張を免除しない。履歴の語があることは記述の意味の正しさを証明せず、同じ文の読みは人が確かめる。
- `message_version_claims` が材料の版を読む。#5949 の単語境界修正は既済の依存として保持し、別の根である「予定を過去の実績として免除する」判定を追加する。版名の直後の肯定形 `will/would/shall be`・`will/would/shall have been`・`am/is/are going to be`・`am/is/are to be` が `sent/posted/drafted/recorded` に繋がる場合は、履歴の語があっても提出対象と照合する。任意の否定・倒置・離れた句を解析する自然言語処理ではない。既存の履歴語による方法が他の文を正しく分類するとの保証も加えない。
- 根拠は 472o の「別の版は出来事の文脈の文だけに在ってよい」という実装上の契約と、提出材料 §B.0 の過去投稿 (`was posted` / `sent on 日付`) と現在の提出対象の区別である。予定だけでは投稿済みの実績を示さない。
- Check 489 が `--self-test` を実行する。既済の単語境界12対照、今回の限定した時制17対照、旧新 consumer 各8対照の計45。旧 consumer は #5949 の固定 commit の実 module をテキスト fixture として保存し、Git blob SHA を確認してから読込む。`run(ctx)` の472l/m/n/o/p全部へ実資料を渡し、対象資料を読む値へ合成1文を足す。正式な提出資料そのものは書き換えない。

- 番号の inventory は Check 472 の本体（`checks_license_submission.py`）が持つ。ここは下位部だけ。
- 472p は digest の先頭値だけでなく、shell の終了コード・stderr・stdin の digest 1 行を照合する。期待する hash を出してから失敗した実行は、添付の確認済みとして扱わない。
- 完了状態の判定は 472c と `_lib_review_commands.py` を共有し、同じ Check から doctest を実行する。欄の対象選択と、利用可能な hash 道具への従来の代替は維持する。
- 472m は `the licence` の行を一意に読み、そのリンク先の本文を `prepare_version_freeze.size()` と同じ範囲（凍結の説明ヘッダを除き、題名から）で数える。表の数と合計だけを互いに合わせても通らない。ドシエ全体の倍率の分母も、この本文の実測を使う。
- 本文の欠損・空・複数の licence 行は照合不能として止める。本文の固定・hash を書き換えず、誤った申告を直す。正常・偽の語数・重複行・空本文・説明ヘッダの対照を 472m 内で毎回実行する。

- Check 489 の 472o 自己対照では、変えるのは提出材料の文だけである。472r が読む写しとライセンス本文の束をこの自己対照の中でだけ一度組み立て、472n と同じ方法で束と引用の照合結果を再利用する。現行側の8例すべてで引用と manifest を読み、判定を行う。通常の検査や別の実行に結果を持ち越さない。

## Change impact

入口（`REVIEWERS.md`）・材料（`ACD-1.0.submission.md` §A・§B.0）・objection-map の形を変えたら、ここの読み方も見直す。

## Audience-specific notes

- **新卒**: 472l〜472p の失敗の文はここから出る。
- **監査人**: 分けた日の consistency の OK の行の集合は、分ける前と同じ（PR の本文に照合を書く）。
- **エンジニア**: `_h472p` は関数の中で import する（元のまま）。

## Touch points

`LICENSES/REVIEWERS.md` / `LICENSES/ACD-1.0.submission.md` / `LICENSES/ACD-1.0.objection-map.md` / `LICENSES/rounds/`

## Related

- `.github/scripts/checks_license_references.py`
- `.github/scripts/checks_license_submission.py`

- 2026-12-23（機械層・統合の依頼 (A)）: 472l の床を、引用の出現の数（≥ 8）から、正規化した異なる引用の数（≥ 6）へ替えた。出現の数は同じ文を 2 度書くと増え、重複を消すと減るので、被覆の物差しにならない（REVIEWERS-RECORD と材料表が同じ 2 文を引き、材料表の中でも 1 文が 2 度 —— 出現 9・異なる 6）。床の由来は、導入（ade84176e）の 3 から e6534db25 で 8 へ。いまの main は 6 で緑。mutation 1 本（REVIEWERS-RECORD の固有の 1 文の引用の印を外す）は、新しい床では RED、旧い床では 8 ≥ 8 で黙って通った。

- 2026-12-23（採掘の指摘）: 自己検査の引用の照合の覚え（`present_once`）は、blob が `loaded`（`load_sources` の覚え）の持つものに限って覚え、ほかは本物の `present` へ渡す。鍵の `id(blob)` が使い回されないのは、blob が `loaded` に残るからである。一時の blob（`at_provenance` の `present(quote, norm(r.stdout))` など）は、解放の後に同じ id を次の文字列が取りうる。いまはその道が自己検査を通らないので、出力は旧と byte で同じ。将来の罠を閉じる直し。
- 2026-12-24（機械層）: Check 472r（ADVISORY）—— 入口の面の引用のうち、モデルを通した片にしか当たらないものを数え、上限（24）を越えたら知らせる。本体は `_lib_snapshot_forms.py`。
- 2026-12-25（機械層）: 2 度定義されていた `message_version_claims` と `message_version_selftest_errors` の旧い方を消した（後の方が効いていたので、挙動は変わらない）。
