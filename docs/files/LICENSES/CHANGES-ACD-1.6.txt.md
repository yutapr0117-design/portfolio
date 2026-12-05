---
file: LICENSES/CHANGES-ACD-1.6.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-05
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-1.6-CHANGELIST.md
---

# LICENSES/CHANGES-ACD-1.6.txt

## What

ACD-1.4 から ACD-1.6 草案への英文の変更一覧（1 つの一覧・議題 71）。2026-12-04 に次版の一覧として作成し、同じ日に「1.5 からの差」から「1.4 からの差」へ書き直した —— 出す版は 1.4 で、1.6 の門と審査者は 1.4 と比べるため（1.5 は提出しない版）。1.5 で入った差は「1.5-N」の印で 1.5 の一覧の番号を保ち、門の読み手が不正確と言った 8 項（errata E98〜E105）は直した語で書く。各項に 1.4 に対する向き（Wider / Narrower / Heavier / Lighter for …）を書く。1.6 で入る差は「1.6-N」。道具が読む「Changes in this draft, relative to ACD-1.5」の箇条と「This draft:」の行は形を保つ。

## Why

長い変更一覧を本文ファイルの外に置き、草案の本文との差を照合できるようにする。

## How

変更の箇条を足し、`_lib_draft_counts.with_changes()` を通して `ACD-1.6-DRAFT.txt` の冒頭へ組み合わせて読む。

## Constraints

一覧の引用・条番号・語数を同じ版の本文と照合する。

**2026-12-05（議題 93）**: 第 1 部（1.5 からの変更の箇条・語数つき）を `CHANGES-ACD-1.6-FROM-1.5.txt` へ移した。この冊は 1.4 からの差の単一の一覧（議題 71）だけを持つ。

## Change impact

確定すると一覧をCHANGELISTの付録へ保存し、このfileは保存先を指すpointerになる。次版の一覧も別fileへ作る。

## Audience-specific notes

- **監査人**: この説明が指すfileの版・状態・根拠を原本で確認する。
