---
file: .github/scripts/checks_license_entry.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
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
```

## Constraints

Check 472p は `submission_gate.canonical_attachment_row` で欄の一意性と先頭の source path を確認し、同moduleの10対照も毎回実行する。再現コマンドの出力が正しくても、審査者へ示す主sourceが違う欄は通さない。

- 472o の履歴の免除は `sent`・`posted`・`record` などを単語全体として照合し、大小文字を区別しない。`present`・`represents`・`unsent`・`unrecorded` の一部で別の版への現在の主張を免除しない。履歴の語があることは記述の意味の正しさを証明せず、同じ文の読みは人が確かめる。
- `message_version_claims` が材料の版を読み、`message_version_selftest_errors()` の12対照を Check 489 が実行する。正式な提出材料は書き換えない。

- 番号の inventory は Check 472 の本体（`checks_license_submission.py`）が持つ。ここは下位部だけ。
- 472p は digest の先頭値だけでなく、shell の終了コード・stderr・stdin の digest 1 行を照合する。期待する hash を出してから失敗した実行は、添付の確認済みとして扱わない。
- 完了状態の判定は 472c と `_lib_review_commands.py` を共有し、同じ Check から doctest を実行する。欄の対象選択と、利用可能な hash 道具への従来の代替は維持する。
- 472m は `the licence` の行を一意に読み、そのリンク先の本文を `prepare_version_freeze.size()` と同じ範囲（凍結の説明ヘッダを除き、題名から）で数える。表の数と合計だけを互いに合わせても通らない。ドシエ全体の倍率の分母も、この本文の実測を使う。
- 本文の欠損・空・複数の licence 行は照合不能として止める。本文の固定・hash を書き換えず、誤った申告を直す。正常・偽の語数・重複行・空本文・説明ヘッダの対照を 472m 内で毎回実行する。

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
