---
file: LICENSES/LEGAL-UNCERTAINTY.md
audience: ai, human (新卒), 監査人, 法律家
last-updated: 2026-11-30
canonical-ref: .github/scripts/measure_legal_uncertainty.py
---

# LICENSES/LEGAL-UNCERTAINTY.md

## What

法的解釈の不確実性の台帳: 数え方、THIRD の第 18 節 の記録の行の形、2026-11-16 の基準線（BASELINE-DATA）。

## Why

オーナーの依頼（2026-11-16）で、不確実性を減らし続ける進み具合を数で言うため。

## How

数は `measure_legal_uncertainty.py` が出し、ここには書き写さない。基準線は `--pin` が BASELINE-DATA に書く。

## Constraints

基準線を書き換えるのは 5 人が決めた日だけ。件数が不変でも、同じ問いの未確認の範囲が狭まることはある。件数減を進展の必要条件にせず、法源・射程・残る問いの内容と合わせて評価する。

## Change impact

THIRD の第 18 節 の行の形を変えるときは、道具の ROW の正規表現と同じ commit で。

## Audience-specific notes

- **法律家**: 問いの一覧は `QUESTIONS-FOR-COUNSEL.md`。この台帳はその数え方であって、問いの中身ではない。

## 2026-12-30 — 測定対象の同一性ゲート

2026-11-16 の BASELINE-DATA は件数（後の pin で問いの鍵）を持つが、入力 commit と blob SHA を持たないため、歴史的測定であり、現行提出本文の不確実性を直接示す根拠ではない。目的文は ACD-1.4-DRAFT、提出対象は ACD-1.4、適用中は ACD-1.6 なので、版をまたぐ差分を黙って比較しない。

現行 main の対象版・ポインタ・質問・errata・jurisdictions・clarity trial の blob SHA と確認日を本体の MEASUREMENT-CONTEXT に記録した。再測定では対象版・source commit・全入力 SHA を先に照合し、違えば新規測定として扱う。件数減だけで法的確実性や OSI 承認を主張せず、変わった問いの鍵、根拠、残る問いを併記する。既存 baseline をこの記録で遡及認証せず、人の決定と正確な入力が揃った時だけ再 pin する。
