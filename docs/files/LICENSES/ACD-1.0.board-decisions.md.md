---
file: LICENSES/ACD-1.0.board-decisions.md
audience: 次のセッションの実装者 / OSI license-review participants / 監査人
last-updated: 2026-12-31
canonical-ref: LICENSES/ACD-1.0.board-decisions.md (blob 7fc395d44a534fa16394787124a0662413a89327, 2026-12-28) / LICENSES/rounds/2026-09-13-osi-board-meeting-minutes-2025-06-to-2026-06.txt / LICENSES/ACD-1.0.review-corpus.md / LICENSES/ACD-OSI-BOTTLENECKS.md (B2 / B10)
---

# LICENSES/ACD-1.0.board-decisions.md

## What

OSI 理事会が**何を決めたか**を、公開議事録という一次資料から分析する文書である。メーリングリストの
議論は `review-corpus.md` と `review-precedents.md` が扱う。リストにある**議論・委員会の勧告・
決定の通知・議事録**は同じものではないため、対象版、決議日、通知日、発信者の資格を分け、通知と
議事録を突き合わせる。逐語の権威は `LICENSES/rounds/` の無改変保存であり、この文書は OSI の説明ではない。

## Why

告知メールだけでは帰結を追えない案件がある。[2025-07-18 の議事録](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/LICENSES/rounds/2026-09-13-osi-board-meeting-minutes-2025-06-to-2026-06.txt#L21)には、重複しプロジェクトで使われていない場合に未承認のまま置き得るという説明がある。ACD についての決議はここから導けない。既存の許諾との実質的な差と、実使用・利用計画の証拠を別々に確認する。

## How

- **[§1 / §1a](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/LICENSES/ACD-1.0.board-decisions.md?plain=1#L18-L45)** では、索引の12回、API のリンクから開けた36回（2005-09-12〜2026-06-29）、別途キーワードを検索した286回を分ける。範囲が重なり得るので足さない。語を手掛かりにした検索には見落としがあり、wiki のリンク切れや空ページもある。
- **§2 / §2a–§2h**: 2025-07-18 の *reject* と *not approved* の区別、重複かつ利用のない場合の留め置き、
  取り下げ後の承認記録、利用・計画の読み、OSD 適合性、waiver とライセンスを分ける記録、
  AI/ML 文書、2019 年の手続き上の区別。両立する読みは本ドシエの読みで、OSI の公表説明ではない。
- **§3**: 正本の調査時点で process ページに区別の説明を確認できなかった記録。
- **§4 / §4a**: 応答しない提出者への権限委任と、起草の品質を理由にした委員会・理事会の扱い。
- **§6**: 有利な事実と、その直後に置く反例・未確定点。
- **§8.1–§8.11**: WTFPL/Fair、NOSA の長さ・複雑さ、カテゴリ、翻訳、0BSD、2005 年の追加テスト、
  非増殖の成文規則、成功見込みを基準にしない記録、カテゴリの位置付け、2004 年の委員会報告。
  これらは時代・発信者・採決の有無を分けて読む。

WTFPL（§8.1）の拒否推奨と最終動議を区別し、0BSD（§8.6）と照合する。[Tiwaz（§2c）](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/LICENSES/ACD-1.0.board-decisions.md?plain=1#L158-L168) では委員会が勧告を保留した。8語連続の一致がなくても、許諾の効果が近い可能性は残る。

## Constraints

- [§7 の限界](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/LICENSES/ACD-1.0.board-decisions.md?plain=1#L735-L742)を先に確認する。逐語は `rounds/` に保ち、分析にはキリル文字等を転記しない（Check 450）。
- 当時の語数測定で `non-OSD` が見当たらなくても、公表された新規ライセンスの審査基準は別に確認する。

- 索引やアーカイブに無いことは、決定が無かったことを意味しない。件数は必ず「公開されている範囲で」と限定する。
- 議事録は決定を記録するが、議論を記録しない。動議だけから理由の分布や OSI の説明を推測しない。
- *reject* / *not approved* の差は調査時に公開説明を確認できず、§2 の「両立する読み」は我々の読みである。
- 歴史的な発言は、発言者の資格、当時の版、実際に採決されたかを確認できる場合だけ根拠として使う。過去の承認を
  ACD の承認保証や stare decisis と扱わない。新しい件数や判断はまず `rounds/` の一次資料を足してから更新する。
- これは凍結済み本文、提出資料、適用中の LICENSE を変更する根拠ではない。第三者に読ませるときは、OSI の公式見解と
  このリポジトリの分析を混同させない。

## Change impact

新しい議事録・決定通知を追加する場合は、一次資料の URL、取得日、対象版、決議日と通知日を記録し、上の区分と限界を保つ。
逐語の在庫（Check 465）と件数の一致（Check 460）を確認する。正本が目安の700行を超えたため、[§9・§10 は続巻](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/LICENSES/ACD-1.0.board-decisions-2.md?plain=1#L16-L26)にある。

## Audience-specific notes

- **監査人**は議事録の動議・採決と通知の対象版を突き合わせる。通知が見当たらない場合も、議事録の公開範囲に限界がある。
- **後任**はアーカイブの測定を `review-corpus.md`、提出そのものの読みを `review-precedents.md`、議事録の分析を本系列に置く。

作成: OpenAI Codex (ChatGPT) · AI-generated
