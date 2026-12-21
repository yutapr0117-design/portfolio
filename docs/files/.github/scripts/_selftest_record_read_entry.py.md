---
file: .github/scripts/_selftest_record_read_entry.py
audience: ai, human, 監査人
last-updated: 2026-12-21
canonical-ref: .github/scripts/record_read.py / .github/scripts/checks_ci_verify.py (Check 489)
---

# .github/scripts/_selftest_record_read_entry.py

## What

読了メモの entry が AS-OF の一セルと LOG の一項目へ保存できる形か、実際の CLI と一時資料で対照する。

## Why

空欄の記録や、表のセル・行を壊すメモが成功として保存されると、読了の説明と候補数を追えなくなる。保存後の修復より前に、入力の形を確かめる。

## How

`python3 .github/scripts/_selftest_record_read_entry.py [checkout] [--json]`。Check 489 からも実行する。

## Constraints

- 合成の三通を一時 mbox に置き、実 record_read と census、行数表同期を実行する。ネットワークへ接続しない。
- 通常の読了、通だけの記録、log-only、dry-run、引用や code span、escape 済みの区切りを正常対照とする。
- 空欄、改行、tab と ASCII 制御文字、AS-OF の未 escape 区切りでは終了2と全記録・cache の bytes/index 不変を要求する。dry-run でも不正入力を成功扱いしない。
- log-only では表へ entry を入れないため、普通の pipe を許す。読みの内容・人の実読・法的な正しさを証明する試験ではない。
- 基準実装へこの試験だけを適用する段階では、入力を拒否しない条件が失敗する。実行結果は CI の終了値とログで確認し、未実行の条件を成功と記録しない。

## Change impact

CLI の保存先・記録書式を変えるときは、拒否時の全記録と index の保持も対照する。

## Audience-specific notes

正式な READ-THREADS、AS-OF、LOG、取得物を試験入力として変更しない。

## scripts の写し（2026-12-21）

`.github/scripts` は最初に 1 回だけ一時 dir へ写します。各ケースは、その写しから hard link でつなぎます（張れない file system では写します）。19 ケースが毎回 270 file を写していて、遅い Mac の profile では 89 秒のうち 20 秒が写しでした。link 先は写しの写しなので、道具が file を書いても repo は変わりません。hard link は symlink と違い、`Path(__file__).resolve()` はケースの dir を指したままです。
