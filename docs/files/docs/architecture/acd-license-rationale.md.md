---
file: docs/architecture/acd-license-rationale.md
audience: ai, human (新卒), 監査人, 採用担当, 学術研究者, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/ACD-1.0.txt (分析対象) / LICENSES/FROZEN.md / LICENSES/SUBMISSION-MATERIALS.md / LICENSE
---

# docs/architecture/acd-license-rationale.md

## What

ACD-1.0 の**設計根拠と旧版の申請準備の記録**。条番号・比較・英文案は 1.0 に対するもの。
適用版・提出予定版は 1.4 であり、現在の提出に本書の XML や宣言文をそのまま使わない。
現行の入口は `SUBMISSION-MATERIALS.md` / `REVIEWERS.md`、版と実際の投稿先は `FROZEN.md`。

- §1 gap 分析（OSI の必須要件「既存で埋まらない gap を埋めること」への回答）
- §2 既存ライセンス 11 種との比較表（非重複の証明）
- §3 **OSD 1–10 適合表**（OSI は提出者に OSD 3/5/6/9 の宣言を求める）
- §4 SPDX inclusion principles 適合表
- §5 主要な起草判断とその理由
- §7 **正直な弱点**
- §8 1.0 用に起草した提出手順と文案

## Why

新しいライセンスは「自由に使える」だけでは通らない。OSI は proliferation 対策として
**既存で埋まらない gap を埋めることを明示的な要件**にし、SPDX も既存テキストとの非一致を
definitive requirement に置く。したがって**根拠文書が無いライセンスは提出できない**。

同時に、**通らない理由も先に書いておく**必要がある。§7 は実使用の薄さ・版の固定・
公有化型ツールに対する OSI の歴史的慎重論を記録している。都合の良い面だけを並べた
ドシエは、査読で覆されたときに信用を失う。

## How (usage)

1.0 の起草判断を読む参考資料として使う。後の版の提出準備には、その版の本文と現行提出資料へ
当て直す。1.0 が未凍結であることや、1.0 の XML が 1.4 に使えることを前提にしない。

## Constraints

- **Check 436** の走査対象に入るため、承認ゲート型の defer 理由を書けない（**承認ゲートではない**運用のため）。
  本書が「提出は人間しか行えない」と書くのは*作業主体*の記述であって、待ちの状態を作るものではない。
- 出典 URL は §9 に集約する。主張の根拠が辿れない状態にしない。

## Change impact

- **ACD-1.0 の本文・機械記述・XML は凍結済みであり、編集しない。**
- 本書の説明を訂正するときは、1.0 の記録と後の版の説明を混ぜず、どの版への分析かを明示する。

## Audience-specific notes

### For AI agents
- 役割タグ: `license-rationale`, `spdx-submission`, `osi-review`, `gap-analysis`

### For human engineers (新卒レベル)
- ライセンスは「気持ち」ではなく**審査基準に対する適合**で通る。基準は公開されているので、
  推測ではなく読んで照合する。

### For third parties
- 独自ライセンスを起草・申請しようとする人にとって、**却下要因を先に潰す**やり方の実例として
  読める。とくに CC0 が OSI で止まった理由（特許不許諾）への対処は再利用しやすい。
