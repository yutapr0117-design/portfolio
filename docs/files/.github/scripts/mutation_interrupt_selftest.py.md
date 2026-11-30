---
file: .github/scripts/mutation_interrupt_selftest.py
audience: ai, human, reviewer
last-updated: 2026-11-30
canonical-ref: .github/scripts/checks_ci_verify.py
---

# Mutation 中断の実 CLI 対照

## What

`mutation_probe.py` を一時 repository へ写し、制御された checker / npx fixture と一時ソースで中断時の挙動を確認する。`python3 .github/scripts/mutation_interrupt_selftest.py --self-test` で実行し、Check 489 からも呼ぶ。

## Why

正常な例外で finally を通ることだけでは、OS の signal による中断を検証できない。実プロセスへ SIGTERM / SIGINT を送り、変更した一時ソースが戻ることと、検査が復元済みのソースを読み続けないことを確認する。

## How

consistency / e2e の正常対照、各々の SIGTERM / SIGINT、連続 SIGTERM、baseline 中断の 8 ケース。子孫は別 process group に入り SIGTERM を無視するので、直接の子だけを止める実装や、復元を先に行う実装を通さない。成功表示の有無と終了コードも照合する。

## Constraints

子孫の停止確認には Linux の `/proc` が必要。検査対象は `TemporaryDirectory` 内だけに作り、実 repository のファイルへは書き込まない。

## Change impact

Check 489 の実行時に対照を回す。fixture の語を変えるときは、通常の検査が通る対照と変更後にだけ失敗する対照を両方維持する。

## Audience-specific notes

- 後任 AI: 実 repository / LICENSES / rounds / 凍結正文を mutation の的にしない。stub は検査と npx の代役で、production runner は変更せず写す。
- レビュアー: Linux の `/proc` で子孫の生存を確認する。通常の 2 ケースが成功し、中断だけが非成功になる対照を維持する。
- 利用者: 一時データと fixture 子プロセスは各ケースの finally で片付ける。この自己検査は本物の Playwright テストや全 mutation の代わりではない。
