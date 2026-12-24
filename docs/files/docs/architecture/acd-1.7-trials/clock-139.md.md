---
file: docs/architecture/acd-1.7-trials/clock-139.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-24
canonical-ref: docs/architecture/acd-1.7-trials/README.md / LICENSES/ACD-1.6-CHANGELIST-4.md
---

# docs/architecture/acd-1.7-trials/clock-139.md

## What

LH-139｜守秘解除後の個別提供と一般公開の間に届いた通知を判定する。OpenAI Codex による未採用の比較資料。

## Why

守秘下で受け取った寄稿を含む版を、一社だけに守秘義務なしで先行提供した。その後、一般公開までに対象ファイルへ別条件を置いた。T458の期限をどの提供に置くか。

## How

受領者が本人の代理か、守秘義務を負うか、当該寄稿を含むかを一つずつ変える。§10.2の期限と§10.4末尾の起点を別に記録する。

## Constraints

議題136・137の範囲で比較する。本文、凍結版、GATE-PIN、提出対象を変更しない。

## Change impact

起草時の再読箇所を示す。法的効果や OSI の判断は未確認。

## Audience-specific notes

- 起草者は事例に対する結論とその根拠を確認する。
- 監査人は引用の一致と意味の維持を別々に検討する。
