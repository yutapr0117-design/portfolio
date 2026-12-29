---
file: .github/scripts/prepare_counsel_packet.py
audience: ai, human, 監査人
last-updated: 2026-12-30
canonical-ref: LICENSES/QUESTIONS-FOR-COUNSEL.md / .github/scripts/checks_ci_verify.py
---

# .github/scripts/prepare_counsel_packet.py

## What

同じ Git commit から、選んだ質問・関連する法側の節・共通の版説明と起草開示・回答方針・凍結本文を、一つの Markdown にまとめる。

## Why

質問集は「一問だけ回答してよい」とするが、依頼時には共通の前提、法側分冊、固定本文を取りそろえる必要がある。問いだけのコピーでは留保や対象版が抜ける。第5問は特許の論点で法側の第2節、権利管理情報の論点で第5節を参照する。どちらか片方だけでは、法律家が読み直す根拠が欠ける。

## How

```sh
python3 .github/scripts/prepare_counsel_packet.py --question 3 --output /tmp/acd-counsel.md
python3 .github/scripts/prepare_counsel_packet.py --question 1 --question 5 --revision HEAD
```

`--question` は繰り返せる。既定では `HEAD` を最初に commit SHA へ解決し、その同じ SHA から全入力を読む。作業中の未コミット編集は混ぜない。`--output` を省けば標準出力、指定すれば新しい file へ完成後に書く。既存 file・symlink は上書きしない。

## Constraints

- 質問の本文・副問・Why we doubt it・共通の開示・How to answer を残す。相対 Markdown リンクの宛先だけを同じ commit の URL へ展開し、文言を要約しない。
- `Question N: the law side` と、分冊名やそのリンクの直後の短い表記 `, question N` を読み、指定された節を番号順に各1回だけ同梱する。第5問なら末尾の `law_sections` は `[2, 5]` になる。問いの番号からは推定しない。
- 分冊名の参照ごとに番号を確認する。別の参照が正しくても、番号を特定できない箇所や欠けた節があれば出力前に止まる。一般の英文の参照表現を網羅しないため、表記を増やす際は自己試験も更新する。
- Which text と canonical-ref の固定版を照合し、その本文の全 SHA256 を FREEZE-DATA と照合する。欠落・重複の質問、欠けた回答方針/開示、曖昧な版、欠けた法側節、凍結hashの不一致では出力を作らない。
- commit・入力file・bytes・SHA256 を末尾へ記録する。外部法源は参照として保持し、この道具が取得・検証したとは扱わない。
- 送信、回答の作成、法的レビュー済みへの変更、正式読了や申請の実行は行わない。

## Change impact

質問集の見出しや共通開示の形式を変えたら、33対照と実資料の全10問の出力を確認する。法的内容や質問の対象版を自動で変える道具ではない。

## Audience-specific notes

依頼する人は抽出物の先頭で対象の問いと commit を確認できる。読む人は元の全文へ戻れ、固定本文も同じ文書内で読める。生成したことは法律家が読んだ証拠にはならない。
