---
file: LICENSES/ACD-1.6-LEGAL-HOLES-REMAINING-2.md
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-30
canonical-ref: LICENSES/ACD-1.6-LEGAL-HOLES.md / LICENSES/ACD-1.6-LEGAL-HOLES-REMAINING.md / LICENSES/ACD-1.6.txt
---

# LICENSES/ACD-1.6-LEGAL-HOLES-REMAINING-2.md

## What

1.6 草案の法的な隙と矛盾の台帳（束 L・議題 81）の、残る行の 2 冊目。LH-141 から後の、状態が「残る」の行（政策で残す・語で閉じない）だけを、本冊と同じ 9 列の表で持つ。

## Why

残る行の 1 冊目（`ACD-1.6-LEGAL-HOLES-REMAINING.md`）が byte の advisory（200,000）の手前に来て、閉じた冊へ移せる行が無かった。議題 147（2026-12-23）で、新しい行をこの冊に置き、1 冊目の行は動かさないと決めた。Check 504 の数え・閉じた根拠の照らし・入口の数は、`_lib_legal_holes.ledger_paths` が `ACD-1.6-LEGAL-HOLES-*.md` を集めて 5 冊を合わせて読む。

## How (usage)

新しい「残る」の行はこの冊の末に足す。残る行が当て直しで開いたら本冊へ戻し、語で閉じたら閉じた冊へ移す。型・状態の語・範囲の規律・読みの回の表は本冊に在る。

1 冊目（LH-140 まで）の行への訂正と当て直しの注も、この冊の「1 冊目の行への注」の節に置く（議題 154・2026-12-23）。段落の頭に「LH-<n> への注（日付・書いた人）」を書き、表の行にしない。注が行の記述を変えるなら、known-limits への効きを注の頭に書き、効くなら同じ PR で known-limits を直す。

## Constraints

- 行の本文は本冊と同じ規律（写しの無い法源で「穴でない」と書かない・語で閉じない行は rounds/ の写しを名指す）。
- この冊に開いている行や閉じた行を置かない。番号は LH-141 から（1 冊目と範囲を重ねない・`misplaced_rows` が照らす）。

## Change impact

冊を足したので、続きの冊を数と名で述べる英文（`REVIEWERS.md`・`QUESTIONS-FOR-COUNSEL.md` の "names the N files …"）は Check 468 系 (n) が冊の数と名に照らす。入口の数の文（Check 504）は 5 冊の合計を言う。

## Audience-specific notes

- 審査者・第三者: 各行の根拠は「案」と「一次の法源」の欄。LH-144〜157 の英語の開示は版ごとに読む。1.6 は [1.6 の開示 §2 の 27〜40](../../../LICENSES/ACD-1.6.known-limits.md#L146-L159)、1.7 は [1.7 の開示 §2 の 27〜40](../../../LICENSES/ACD-1.7.known-limits.md#L169-L182) と照らす（Check 510）。議題 204 の (2) は編集する版を決めた。1.8 での個別の採否は、[合議の記録](../../../LICENSES/ACD-1.7-CHANGELIST.md) とその版の条文で確かめる。
- AI（次のセッション）: 新しい「残る」の行はこの冊に、開いている行は本冊に足す。
