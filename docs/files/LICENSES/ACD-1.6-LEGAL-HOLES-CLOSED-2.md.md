---
file: LICENSES/ACD-1.6-LEGAL-HOLES-CLOSED-2.md
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-13
canonical-ref: LICENSES/ACD-1.6-LEGAL-HOLES.md / LICENSES/ACD-1.6-DRAFT.txt
---

# LICENSES/ACD-1.6-LEGAL-HOLES-CLOSED-2.md

## What

1.6 草案の法的な隙と矛盾の台帳（束 L・議題 81）の続きの冊。状態が「閉じた」の行のうち、番号が LH-61 以上のものを、本冊と同じ 9 列の表で持つ。

## Why

閉じた冊 `ACD-1.6-LEGAL-HOLES-CLOSED.md` が byte の advisory（100,000）を越え、ceiling（160,000）の手前に来た（145,306 バイト）。行の本文を変えずに移した（2026-12-13）。Check 504 の数え・閉じた根拠の照らし・入口の数は、`_lib_legal_holes.ledger_paths` が `ACD-1.6-LEGAL-HOLES-*.md` を集めて 4 冊を合わせて読む。

## How (usage)

LH-61 以上の行が閉じたらこの冊へ、LH-60 までは前の冊へ移す。閉じた行が当て直しで開いたら本冊へ戻す。型・状態の語・範囲の規律・読みの回の表は本冊に在る。同じ LH が 2 冊に在ると Check 504 が拾う。

## Constraints

- 行の本文は本冊と同じ規律（写しの無い法源で「穴でない」と書かない・語で閉じない行は rounds/ の写しを名指す）。
- この冊に開いている行や残る行、LH-60 までの行を置かない。

## Change impact

行の状態が変わったら、その状態の冊へ移す（同じ PR で）。入口の数の文（Check 504）は 4 冊の合計を言う。

## Audience-specific notes

- 審査者・第三者: 各行の根拠は「案」と「一次の法源」の欄。
- AI（次のセッション）: 新しい行は本冊に足す。
