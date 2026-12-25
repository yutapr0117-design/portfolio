---
file: docs/architecture/acd-1.7-trials/audit_trial_pairs.py
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-25
canonical-ref: docs/architecture/acd-1.7-trials/README.md / LICENSES/ACD-1.6-CHANGELIST-4.md (議題 137)
---

# docs/architecture/acd-1.7-trials/audit_trial_pairs.py

## What

引用の変化と意味の変化を区別して再計算できるようにする。

## Why

試案を読み取り専用で扱う比較用の検査を追加。KL17とQR17は部分集合でも照合でき、全件モードでは欠番と未検査の条を検出する。

## How

自己検査は正常1例と異常7例を通過。単独ファイル、全件、未知の除外番号も検証済み。ライセンスの意味や法的効果は判定しない。

## Constraints

OpenAI Codex 作成。議題137・157の未採用資料。法的判断やOSIの見解を示すものではない。 凍結版・草案・提出資料は変更しない。

## Change impact

内部比較用。参照先の変更時に引用と判断を再確認する。

## Audience-specific notes

- 起草担当は判断が変わる条件を記録する。
- 統合担当は議題136に沿って採否を別に扱う。
