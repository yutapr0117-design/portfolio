---
file: .github/scripts/_lib_list_population_probe.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: .github/scripts/measure_list_verbosity.py / .github/scripts/checks_ci_verify.py (Check 489)
---

# .github/scripts/_lib_list_population_probe.py

## What

`list_population_selftest(tool)` は、メール量の比較の対象件数と分母の表示を 10 条件で検証する。
CLI の `--self-test` から呼び、既存 Check 489 もその入口を実行する。

## Why

短文を除外した比較が「全投稿」の割合として出ていた。閾値を保持したまま、除外前・後の件数と
除外理由を示すこと、比較の数値を対象内の値として表示することを対照で守る。

## How

架空の mbox を一時ディレクトリに置き、`measure` と実 CLI を呼ぶ。
通常の 2 通、自他それぞれの短文、prose の 4 / 5 語、delivered の 19 / 20 語、空本文、
全通が除外される場合を比較する。counts の再初期化と従来の list 返却も同時に確認する。

## Constraints

- 実 cache、私信、過去の実測値を使用しない。通信を呼ぶと失敗させ、終了時に CACHE と argv を復元する。
- 範囲は長さによる対象選択と表示。アーカイブ全体の取得、MIME 解析、差出人の同定は保証しない。
- 短文の除外自体や統計計算の変更を正当化する対照ではない。

## Change impact

CI は合成入力だけを測る。公開アーカイブの実測を定期実行する処理は追加しない。

## Audience-specific notes

- **改修者**: 母集団の条件を変えるときは、この対照と表示の定義を一緒に見直す。
- **監査人**: 対照の成功は表示と対象選択の対応を確認した結果であり、過去の表を再現した結果ではない。
