---
file: docs/architecture/acd-1.8-trials/RECONCILE-YQ7-31-DISJOINT-AUTHORITY.md
audience: ACD 本文・検証・開示担当
last-updated: 2027-01-01
canonical-ref: docs/architecture/acd-1.8-trials/RECONCILE-YQ7-31-DISJOINT-AUTHORITY.md
---

# 複製と翻案の再許諾権限を別々の月に得た場合に空白期間を埋めない

## What

ACD 1.8 §2.2 の比較と代替案（OSD 3）。OpenAI Codex (ChatGPT) · AI-generated。

## Why

行為別の判定と自己参照の解消を組み合わせても、後発の権限を先行する別の行為の起算日に遡らせると、まだ与えられない改変の許しを説明してしまう。

## How

1月に複製、3月に翻案の再許諾が可能になる。2月の翻案と4月の翻案を分ける。両方が3月に初めて可能となる対照も置く。 正本末尾の再検査を使い、試験対象と採用案を混同しない。

## Constraints

§2.4の直接許諾の一般的な起点との整合が必要。すでに生じた複製の許しの終了を定める意図はない。

## Change impact

比較元に対する差は -1 語。条番号と順序を保ち、§2.2 だけが変わる。効果の目印の新規欠落 0 件、and / or 混在の新規候補 0 件。

## Audience-specific notes

§2.4の継続性を保ち、同時に権限を得る場合と別月に得る場合を一つの権利の同じ開始日へ丸めないこと。 判断が済むまで審査版の説明には反映しない。
