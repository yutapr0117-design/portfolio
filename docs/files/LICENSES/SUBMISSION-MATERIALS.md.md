---
file: LICENSES/SUBMISSION-MATERIALS.md
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
last-updated: 2026-12-01
canonical-ref: LICENSES/ACD-1.0.submission.md / LICENSES/ACD-1.0.review-rules.md / LICENSES/OSI-APPROVAL-PLAN.md
---

# LICENSES/SUBMISSION-MATERIALS.md

## What

**license-review へ出す日に使う材料表（2026-10-26 新設）。** OSI が提出で求める項目ごとに、事実・根拠の所在・弱い答えの正直な書き方を並べ、先に自分から名指すと良い反論と、1.0 投稿以降に変わったことをまとめた。**送る文面ではない。**

## Why

提出メールはオーナーが自分の言葉で書く（B14）。本書は申請日の手順と材料の所在をまとめる。`ACD-1.0.submission.md` §B.0 も 2026-11-23 に完成メールから ACD-1.4 の事実の箇条へ変わったので、版名・添付本文・英語の要件をそちらと照合する。どちらも送信文面ではない。

## How

提出対象は `ACD-1.0.submission.md` の SUBMISSION-TARGET を参照し、条番号と値をその版に当てる（現在は確定した 1.4）。変わる数を測り直すコマンドは §0 にある。§B.0 の語数は材料の量で、送るメールの目安にはしない。

## Current state

The source's 2026-11-25 note is a historical observation, not a current status. Check `LICENSES/FROZEN.md` `POSTED-VERSION` / `POSTING-REJECTED` markers and rerun `python3 .github/scripts/submission_gate.py <version>` for the current 30-day window, rejection, and reachability state. This mirror does not claim that a submission was received or that a window started.


基準 4 の明晰さは、読みの記録と修正の記録を持つことだけでは証明できない。errata の Status を版ごとに読み、
後継草案での修正を提出対象 1.4 の修正に数えない。E95 と E96 は、旧「見つけたものは閉じた」という説明に対する具体的な反例である。
基準 6 は受領者だけでなく Dedicator・寄与者の役割にも当てる。受領者の無条件の許可を、Dedicator の約束や
§2.6 の特定義務が存在しないことへ広げない。対象外の素材をファイルごとに識別する具体例を採用案内へつなぎ、
履行可能性と法的有効性・第三者の権利の許諾を区別する。
法的レビューの欄では、レビューの有無・弁護士による起草を開示する要件と、レビューを既に受けているかという
実体を区別する。開示が必須という発言と弁護士レビューは必須でないという発言を対立扱いにせず、
レビューが無いという事実と、それによる実質上の弱点は残す。
承認の価値の欄は、OSI の共通の判断と一覧掲載を、個別素材の権利調査や本文の確認の代わりにしない。
ACD の受領者に条件が無いことと、Dedicator を保護する免責・責任制限があることを両立させ、
承認を求める理由はオーナーが自分の言葉で述べる。
提案タグは利用可能な一覧に照らす項目で、proliferation category や提出区分と混同しない。採用件数による
提案資格の制限を作らず、OSI の License Tagging 節の現況を提出日に確認する。英語の §A と同じ区別を保つ。

提案タグは利用可能な一覧に照らす項目で、proliferation category や提出区分と混同しない。採用件数による
提案資格の制限を作らず、OSI の License Tagging 節の現況を提出日に確認する。英語の §A と同じ区別を保つ。

## Constraints

- Kneschke の機械可読性は、2021 年後半の利用時点と主張・立証の限定を保つ。2026-12-01 の AI の照合は第三者掲載の判決文によるもので、本人・弁護士の既読や自然言語の留保の一般的な無効を意味しない。

- UrhG §60d の留保によらない利用は、科学研究目的・適法アクセス・受益者資格等の法定要件を満たす範囲に限る。研究目的という語だけで許容されるとしない。

- ドイツの研究 TDM の留保不要という説明をプログラム自体の分析へ広げない。UrhG 69d 条 6 項の 60d 条からの除外と、4 項・44b 条の別経路を区別する（2026-12-01・AI による公式本文の直接照合）。

§0 の添付作成は prepare_submission_attachment.py を使い、SUBMISSION-TARGET と全文pinと Canonical text の宣言に合う bytes を保存する。生成の成功を提出日ゲートの通過や送信済みの印にしない。

- 貼れる英文を置かない（識別子と URL を除く）。
- 要件の権威は OSI の process ページ。提出の直前に原典を読み直す。

## Change impact

出す版の条番号が変われば表の条番号も当て直す。

2026-12-01: OSAID の行は、Code の承認済みライセンス要件と Data Information / Parameters の terms を区別する。過去の調査記録の一律の結論を現行の判断として使わず、実際の提供条件・資料一式・配布時の自由の表明を確かめる。
OSI の 2026-10-17 の 126 本測定は原入力が公開リポジトリに無く、同じ byte による再現をここからは行えない。同じ API URL の再取得は新しい測定として、入力・取得日時・完全な hash・script の commit・出力を結んで記録する。

## Audience-specific notes

- **オーナー向け**: §0 の順に進め、§1 の表を見ながら書けば要件の漏れが出ない。
