---
file: LICENSES/ACD-OSI-BOTTLENECKS.md
audience: ai, human (新卒), 監査人, 学術研究者, 第三者全般
last-updated: 2026-12-29
canonical-ref: LICENSES/ACD-OSI-BOTTLENECKS.md / LICENSES/ACD-1.0.against.md / LICENSES/ACD-1.0.errata.md / LICENSES/AS-OF.md
---

# LICENSES/ACD-OSI-BOTTLENECKS.md

## What

[正本](../../../LICENSES/ACD-OSI-BOTTLENECKS.md)は、ACD の OSI 審査上の阻害要因を分類する唯一の canonical register である。現在の正本の英語索引は B1〜B15 の15項目を持ち、各項目に問題、重大度、現状、誰が動かせるかを記録する。詳細な事実・推論・予測・反対側は正本の各節と against/errata/AS-OF の一次記録で確認する。

この公開ミラーは索引の役割と正本への導線を説明する。提出対象 ACD-1.4、適用中 ACD-1.6、次版草案の作業場を混ぜず、ボトルネックの状態は正本の現行表を採る。

## Why

審査者が古い公開要約だけを読むと、阻害要因の件数・重大度・担当を誤認する。正本とミラーの更新日や項目数が異なる状態は、レビュー対象の状態を再現できず、開示の信頼性を下げるため、ミラーは現在の索引へ直接導く必要がある。

## How

正本の更新日と英語索引の項目範囲をこの説明へ同期する。新しい B 項目、統合、状態変更の詳細は正本へ記録し、ミラーには独立した件数や status の複製を増やさない。正本の What/Why/How/Constraints/Change impact/Audience-specific notes を先に読む。

## Constraints

- **正本が権威**: B1〜B15 の現在の内容、重大度、解消可能性、OSI 依存性は正本で判定する。
- このミラーは分析本体・凍結本文・提出本文ではなく、公開読者向けの案内である。
- 過去の集計値を再掲する場合は、現在の値と混同しないよう日付と歴史的状態を明示する。

## Change impact

- 正本の更新日、B 項目の追加・統合・削除、索引の構造が変わったら、このミラーの版境界と canonical 導線を確認する。
- 適用版や提出対象を変更しても、凍結本文の SHA と SUBMISSION-TARGET は別の正本として扱う。

## Audience-specific notes

- **審査者**: 15項目の現行索引から、各項目の根拠と反対側へ進める。
- **監査人**: ミラーの件数ではなく正本の B1〜B15 と更新日を照合する。
- **AI agents**: 古い「13項目・12クラス」という現在形を状態判定に使わず、正本の現行表を取得してから作業する。
