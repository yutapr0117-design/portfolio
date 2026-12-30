---
file: LICENSES/ACD-1.0.errata-2.md
audience: OSI license-discuss / license-review participants / licence reviewers / 次の版の実装者
last-updated: 2026-12-28
canonical-ref: LICENSES/ACD-1.0.errata.md (件数・理由・E1〜E58・索引) / LICENSES/ACD-1.0.txt (凍結本文) / LICENSES/FROZEN.md
reachable-via: LICENSES/ACD-1.0.errata.md
---

# LICENSES/ACD-1.0.errata-2.md

## What

ACD-1.0 の既知の欠陥台帳の続き（E59〜E116）。親の E1〜E58 と同じ列・番号・状態規則を使い、親の冒頭にある件数と番号索引から到達する。2026-11-30 のサイズ分割後も行は改番・改文・削除していない。

## Why

親ファイルが advisory size budget を越えたため後半を分冊した。これは欠陥を別扱いにしたり、後の版で閉じた行を消したりするためではない。親が数える 115 件には本書の行も含まれ、E84 は欠番である。

## How (usage)

- 新しい E は本書末尾へ追加し、親の索引・件数・更新日を同じ変更で確認する。
- E109〜E111 は ACD-1.6 の変更一覧に残る誤記・矛盾で、1.7 draft 用に訂正予定だが、1.6 の凍結・適用状態を遡って変えない。
- E112〜E116 は承継者の特許、後日の予約、機械生成の Contribution、登録意匠、部分留保の読みを含む。後の草案で閉じても ACD-1.4 の凍結本文の開示は残る。
- 行の根拠・対象版・逆側・未確認の法的限界はこの分冊の正本で確認する。公開ミラーは概要であり、表の代替ではない。

## Constraints

- ライセンス本文、LICENSES/FROZEN.md、SUBMISSION-TARGET、正式提出・採決は変更しない。
- E の状態は版ごとに読む。「1.6 draft で closed」は ACD-1.4 が修正済みという意味ではない。件数は親子両方を機械的に数え、古い要約の日付から現在状態を推測しない。
- OSI のレビュー手続（https://opensource.org/licenses/review-process）と OSD（https://opensource.org/osd）は外部基準であり、台帳の記録・議題・草案はそれらの採否を代行しない。

## Change impact

2026-11-30 の要約から更新し、正本の 2026-12-28 更新日、親子の分冊関係、E109〜E116 の現在の版境界を入口に反映した。親ミラーと一緒に更新することで、E 番号を追った読者が古い 1.1/1.2 の説明で止まらず、現在の不利な側と正本へ到達できる。

## Audience-specific notes

- **審査者**: 親の索引から E 番号で本書へ来て、該当行の本文・対象版・逆側を確認する。
- **次の実装者**: 親の件数を手書きで変えず、両方の表を数えてから更新する。
- **監査人**: 分冊は内容の優先度や修正状態を意味せず、配置だけを変えたもの。