---
file: LICENSES/rounds/2000-03-license-discuss-gpl-revocation-cphack-observed.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-12
canonical-ref: LICENSES/rounds/README.md (置き方の規約) / LICENSES/ACD-1.0.review-readings.md
---

# LICENSES/rounds/2000-03-license-discuss-gpl-revocation-cphack-observed.txt

## What

2000 年 3 月の `license-discuss` の "Wired Article on the GPL"（3〜4 月・43 通）から 15 通。cphack の著作者が GPL で配った後に著作権を譲渡し、譲受人が配布を止めようとした件で、GPL は撤回できるか、署名した書面の無い許諾は後の譲渡に優先するか（合衆国法典 17 編 205 条 (e) の写し）、条件が対価になるかを論じた。

## Why

撤回と譲渡と対価の問いを list が扱った、読んだ中で最も古い記録である。ACD の §2.2（撤回しない）、§2.8（譲受人も拘束される）、§4.1（撤回できない許諾）と、条件を課さない設計の費用（受領者が満たした条件を対価にできない）に当たる。読みは `ACD-1.0.review-readings.md` §1.191、不利な事実は `ACD-1.0.against.md` #324 と #152 の追記。

## How

Aが配布し、Bがコピーを受けた後にAが著作権をCへ譲った事例で読む。草案ではBへの直接許諾は§2.4、既に提供したコピーへの追加制限は§7.1、Cの地位は§7.2で確かめる。配布サイトを閉じた日をBの許諾終了日として扱うと三つの問いが混ざる。

[ACD-1.5 草案 §2.4](https://github.com/yutapr0117-design/portfolio/blob/273994e058e5ae9bd55ae204e2d72de6838e69c6/LICENSES/ACD-1.5-DRAFT.txt#L172-L176) ／ [ACD-1.5 草案 §7.1](https://github.com/yutapr0117-design/portfolio/blob/273994e058e5ae9bd55ae204e2d72de6838e69c6/LICENSES/ACD-1.5-DRAFT.txt#L333-L337) ／ [ACD-1.5 草案 §7.2](https://github.com/yutapr0117-design/portfolio/blob/273994e058e5ae9bd55ae204e2d72de6838e69c6/LICENSES/ACD-1.5-DRAFT.txt#L339-L352) ／ [GPLv3 本文](https://www.gnu.org/licenses/gpl-3.0.html)

公開アーカイブのローカルの写しから 2026-11-12 に切り出した。先頭に最小限のヘッダを足し、`----- begin verbatim -----` より下は無改変である。どの通も切っていない。

## Constraints

無改変保存の場所なので本文を直さない（`rounds/README.md`）。

## Change impact

`ACD-1.0.review-readings.md` §1.191 と `ACD-1.0.against.md` の行がこのファイルを引く。消すと引用の照合（`verify_dossier_quotations.py --rounds`）がその引用を確かめられなくなる。

## Audience-specific notes

- **監査人**: 引用は元のアーカイブの月に当てて確かめられる。
