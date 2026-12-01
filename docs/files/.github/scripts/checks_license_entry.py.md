---
file: .github/scripts/checks_license_entry.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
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

- 472o の履歴の免除は `sent`・`posted`・`record` などを単語全体として照合し、大小文字を区別しない。`present`・`represents`・`unsent`・`unrecorded` の一部で別の版への現在の主張を免除しない。履歴の語があることは記述の意味の正しさを証明せず、同じ文の読みは人が確かめる。
- `message_version_claims` が材料の版を読む。#5949 の単語境界修正は既済の依存として保持し、別の根である「予定を過去の実績として免除する」判定を追加する。版名の直後の肯定形 `will/would/shall be`・`will/would/shall have been`・`am/is/are going to be`・`am/is/are to be` が `sent/posted/drafted/recorded` に繋がる場合は、履歴の語があっても提出対象と照合する。任意の否定・倒置・離れた句を解析する自然言語処理ではない。既存の履歴語による方法が他の文を正しく分類するとの保証も加えない。
- 根拠は 472o の「別の版は出来事の文脈の文だけに在ってよい」という実装上の契約と、提出材料 §B.0 の過去投稿 (`was posted` / `sent on 日付`) と現在の提出対象の区別である。予定だけでは投稿済みの実績を示さない。
- Check 489 が `--self-test` を実行する。既済の単語境界12対照、今回の限定した時制17対照、旧新 consumer 各8対照の計45。旧 consumer は #5949 の固定 commit の実 module をテキスト fixture として保存し、Git blob SHA を確認してから読込む。`run(ctx)` の472l/m/n/o/p全部へ実資料を渡し、対象資料を読む値へ合成1文を足す。正式な提出資料そのものは書き換えない。

- 番号の inventory は Check 472 の本体（`checks_license_submission.py`）が持つ。ここは下位部だけ。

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
