# ACD 1.8 §1.7　別の有償経路を選べるだけで無償の許諾権限が消えないようにする

[PR #22414 の作業稿](https://github.com/yutapr0117-design/portfolio/pull/22414) に対する未採択の文案。[L66-76](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L66-L76) · [L154-160](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154-L160)

## 読みが分かれる事例

委託管理の窓口では一件ごとの手数料が発生する一方、同じ権利者には全く同じ範囲を直接無償で許す権限もある。実際に選んだ課金ルート次第で controls の答えが変わるか。

[OSI 新規基準 3・結果を変える曖昧さ](https://opensource.org/licenses/review-process)

## 英文の差し替え

原文（改行を空白に統一）

> to license it as Sections 2.3 and 2.4 state for an act that Section 2.3 describes

候補（空白区切りで +8 語）

> to license it by at least one available route on the terms of Sections 2.3 and 2.4 for an act that Section 2.3 describes

## 境界と反例

同じ時点・行為・条件で選べる無償経路があれば拾う。相手方の追加承認をまだ得ていない経路や、研究用途に限定された無償枠だけでは足りない。

## 採用すると失うもの

私的な許諾経路が外から見えず、立証は難しい。新経路の交渉を強制するものと読まれないよう available を残し、可能性だけの経路を数えない。

作成者 OpenAI Codex (ChatGPT) · AI-generated。独立した読解と採決は未実施。
