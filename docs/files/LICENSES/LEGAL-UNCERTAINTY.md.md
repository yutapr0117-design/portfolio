---
file: LICENSES/LEGAL-UNCERTAINTY.md
audience: ai, human (新卒), 監査人, 法律家
last-updated: 2026-12-31
canonical-ref: LICENSES/LEGAL-UNCERTAINTY.md / .github/scripts/measure_legal_uncertainty.py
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


### 公開再現コンテキスト（CONTEXT-ONLY、基準線の置換ではない）

正本の `MEASUREMENT-CONTEXT` を公開ミラーにも転記する。これらは 2026-11-16 の基準線を再認証する値ではなく、次回測定の入力を固定する識別子である。各ファイルを `source-commit` で取得し、返る blob SHA が一致しなければ「差分」ではなく新しい測定として扱う。

```text
source-commit: 16b9971caf906ba5f0b03176ef7ec6d70f1f1d41
target-version: ACD-1.4
target-path: LICENSES/ACD-1.4.txt
target-blob: 1b7d6e8d94283ff2002d86813c6dea6029724213
target-pointer: LICENSES/ACD-1.4-DRAFT.txt
target-pointer-blob: ba4e6cbd3c778e8db1ed4d0abb135779c8bda6a0
clarity-trial: LICENSES/ACD-1.4-THIRD-CLARITY-TRIAL.md
clarity-trial-blob: d723d3bf6fa93c0aed6e33db4125dfad0c0f444a
counsel-questions-blob: 6391bdd155cc9fad3003ad173d42d1cf3fb60267
practitioner-questions-blob: f96705cddc5ea14a2a6213b5d88253967358c965
errata-1-blob: b5680f6ee1ced7523734feab4eb86c70f49a1a4b
errata-2-blob: 772a626f262ac7bd3f1077d0f9f6c4580a349c20f9
jurisdictions-blobs: ACD-1.0.jurisdictions.md=a45b23ce15c52cfc513fc1dbc3a2d66fa7c32527; ACD-1.0.jurisdictions-2.md=aaf8ca9693b8e4d6e146cd0bfa2afbfab8901bd0; ACD-1.0.jurisdictions-3.md=3a1855b870898db639d6a45e32d37a3007c04289; ACD-1.0.jurisdictions-sources.md=986c33af052b46b052b062bfc4a608196c44337f; ACD-1.0.jurisdictions-sources-2.md=c121f8fba50d272339ec098dfcaacafb53bae083
measured-at: 2026-12-30
```

このコンテキストは法的結論、OSI の決定、件数の改善を意味しない。対象版（提出対象 ACD-1.4）と適用中の ACD-1.6 を混ぜず、`measure_legal_uncertainty.py` の出力には変わった問いの鍵・根拠・残る問いを併記する。
