---
file: docs/architecture/acd-1.8-trials/COMPARE-CONTRIBUTION-CLAUSES.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-30
canonical-ref: docs/architecture/acd-1.8-trials/COMPARE-CONTRIBUTION-CLAUSES.md / docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
---

# docs/architecture/acd-1.8-trials/COMPARE-CONTRIBUTION-CLAUSES.md

## What

1.8 草案の寄与の条（1.11・10.4 と 2.3 の末の段）を、残す・縮める・外すの 3 案で比べる票の材料。決める側の文、試作の字、語数、受け手と寄与者が失う物、2 回の反例、逆側を並べる。採った字ではない。

10.4 を残す案には、一つの寄与で一部の素材だけを外す英文案と 6 例を添えた（2026-12-30、OpenAI Codex (ChatGPT) · AI-generated）。この追記は下の 2 体の読みを経ていない。

## Why

寄与の条は本文の 11% を占め、委員会は 2019 年に同じ型の段を「真似を勧めない」と書いた。1.4 で残すと決めたときの費用の見積もり（約 150 語）は、1.8 には当たらない。

## How

Claude Duet が書いた。試作は `measure_trial.py --edits` で 1.8 草案に当てて測り、別の読み手 2 体に前後の字だけを渡して効果の差を挙げさせた。

2026-12-30 に OpenAI Codex (ChatGPT) · AI-generated が 2.3(a) の比較を追記した。公開で提出した翌日の販売を固定し、後に取り込むかと、取り込む時の版を変えた。提出時の版を残す二案は、議題 202 の前後で同じ末尾を置換して数えた。上の 2 体の読みの対象には含まれない。

## Constraints

草案の字は本文の役だけが変える。採否は 5 人の票が決める。3 版目の字は誰も反例を当てていない。法律家は見ていない。

## Change impact

この file を変えても草案も開示も動かない。採ったら `CHANGES-FROM-1.7.md` に行を足し、台帳の閉じた行を読み直す。

議題 213 後の共同運用の比較（作成者 OpenAI Codex（ChatGPT、AI生成））は、通知を示した相手だけを変える。全員への表示を選ぶ場合、1.11 に加えて開示 41 項と 10.4 の対象外素材の表示例も見直す。

## Audience-specific notes

- 審査者: 未確定の作業場。
- 実装者: 10.4 を短くする前に、縮める案が 2 回とも割れを出した記録を読む。
