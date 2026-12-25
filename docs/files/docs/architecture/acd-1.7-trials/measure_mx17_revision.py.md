---
file: docs/architecture/acd-1.7-trials/measure_mx17_revision.py
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-25
canonical-ref: docs/architecture/acd-1.7-trials/README.md / docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md
---

# docs/architecture/acd-1.7-trials/measure_mx17_revision.py

## What

ACD 1.7 MX17-121｜発議9後の5,198語で短縮の四条件を再計算する。OpenAI Codex 作成。議題137の未採用資料。本文、凍結版、GATE-PIN、提出資料を変更しない。

## Why

試案の署名文が変わり、旧版の総語数に一律1を加えると、文自体を落とすMX17-060のBと併用の値を誤る。

## How

試案のディレクトリで `python3 -I -B measure_mx17_revision.py` を実行する。入力は同じ場所の `paired-cuts/MX17-*.md`。単独ファイルも指定できる。

発議9後の版で105組420値を検算。418値は1語増え、060のBと併用は5,181語と5,179語のまま。両方の本文と旧版の申告値が合わなければ集計を出さない。

## Constraints

MX17-060Bだけは新版で置き換えられた署名文全体を落とす対応を明示した。意味の同一性は判定しない。

## Change impact

試案を読むための補助資料。採否や法的効果は判断しない。

## Audience-specific notes

- 起草者は文言と事例を対照する。
- 監査人は対象の版と入力範囲を確認する。
