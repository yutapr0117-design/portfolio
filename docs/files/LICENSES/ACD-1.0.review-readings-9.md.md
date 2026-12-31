---
file: LICENSES/ACD-1.0.review-readings-9.md
audience: OSI license-review / license-discuss participants, licence reviewers, 監査人, 後任 AI
last-updated: 2026-12-31
reachable-via: ACD-1.0.review-readings.md
canonical-ref: LICENSES/ACD-1.0.review-readings-9.md (blob 36e67fb2e353ef320d5396195535b1d1a6210072, 2026-12-28) / LICENSES/ACD-1.0.review-readings-8.md / LICENSES/READ-THREADS.txt / LICENSES/AS-OF.md
---

# LICENSES/ACD-1.0.review-readings-9.md

> これは正本の公開ミラーであり、採掘記録の結論や法的意見の代替ではない。逐語引用・帰属・限界は正本を参照する。

## What

正本は `review-readings-8.md` から続く採掘記録で、**§1.535〜§1.550**（UTF-8 で160,584 bytes）を収録する。節番号は共有系列で、§1.551以降は `ACD-1.0.review-readings-10.md` に続く。ここで扱うのは件数censusではなく、アーカイブの発言を一次資料へ結び、ACDに当たる所と当たらない所を反対材料と一緒に記録する作業である。

## Why

前冊が Check 495 の目安（160,000 bytes）を超えたため、既存の引用先を動かさずに分冊した。本冊もその目安を超えている。[末尾の分冊記録](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/LICENSES/ACD-1.0.review-readings-9.md?plain=1#L397)を参照。

## How

`REVIEWERS.md` から `ACD-1.0.review-readings.md` の索引を経て本冊を開く。各節で発言の帰属と反対材料を対にして読む。

- **§1.535**: Covered Right／Patent Claim の譲渡を献呈に服させる約束（7本の承認済み本文での不在、CECILL-2.1の特許限定の反例）、CALの受益者、EPLの第三者受益否定、米UCC §9-321(b) と日本特許法99条の射程を比較する。
- **§1.536–§1.538**: RMI除去、立証負担・登録書類、Apertusの参照版固定を扱い、0BSD等の反例と「記録が法的効果を確定しない」限界を残す。
- **§1.539–§1.543**: AIDL-1.0の出自開示・AI起草・行動規範・取り下げ、PMP-SBsSLの人格権・名称・CC0比較を追う。決定者の発言は、ACDに直接の判定を与えたものとして扱わない。
- **§1.544–§1.550**: censusの点数順から決定者の未引用発言を読み、特許許諾、OSD解釈、提出の完全性、redline、免責、再利用性、実運用、短さ／平易さへの賛否を有利・不利の両面で配置する。
- 各節には、引用の取得経路、役割時点、ACDに当たる範囲、反例、**establishしないこと**、必要に応じて「反映」先を残す。

## Constraints

- 更新元は正本 blob `36e67fb2e353ef320d5396195535b1d1a6210072`。正本の節番号・引用帰属・反対材料を短く写し、ミラーに新しい件数や結論を発明しない。
- ここで引用される発言は多くが第三者のライセンス審査に関するもので、ACDを読んだ審査判断ではない。委員・理事・個人の資格、点数表の範囲、法域の効果は正本の限りを超えて推論しない。
- §1.535の新しさ、受益、担保の効力、§1.543の人格権、§1.544以降の提出評価は、この記録だけでOSI承認を証明しない。正本の「この節が establish しないこと」を優先する。
- 逐語引用は `rounds/` か入口の manifest で照合する（Check 472n / 476）。引用ブロックは行頭の `>` を考慮して行ごとに確認する。

## Change impact

読了は `record_read.py`（論点がない場合は `--log-only`）で AS-OF・READ-THREADS に反映する。register・against・errata の更新は読んだ人が行い、本文の候補は本文担当へ渡す。凍結本文、適用 LICENSE、提出対象は変更しない。

## Audience-specific notes

- **審査者**は [§1.535](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/LICENSES/ACD-1.0.review-readings-9.md?plain=1#L13-L22) の比較対象と例外を確認し、調べた7本の範囲を超えて一般化しない。
- **後任**は続巻を確認し、共有節番号（Check 500）と分冊の目安（Check 495 / 454）を守る。

作成: OpenAI Codex (ChatGPT) · AI-generated
