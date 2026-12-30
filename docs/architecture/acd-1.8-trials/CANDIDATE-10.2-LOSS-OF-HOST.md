# ACD 1.8 §10.2　発行後に全文リンクのドメインが第三者へ移ったときの原文を固定する

[PR #22414 の作業稿](https://github.com/yutapr0117-design/portfolio/pull/22414) に対する未採択の文案。[L522-526](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L522-L526) · [L450-458](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L450-L458) · [L499-516](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L499-L516)

## 読みが分かれる事例

有効な版番号を添えた配布の一年後、全文リンクのドメインが失効して別会社の有料規約に差し替わった。後から取得したページを初版の許諾文と扱えば、同じパッケージに異なる制約が付く。

[OSI 新規基準 8・文書単体での完結性](https://opensource.org/licenses/review-process)

## 英文の差し替え

原文（改行を空白に統一）

> even without an accompanying copy of this text.

候補（空白区切りで +17 語）

> even without an accompanying copy of this text. A later change at a linked location cannot substitute another text for the version identified when applied.

## 境界と反例

適用時に特定できた版を維持し、差替え先の規約を自動採用しない。最初から識別子とリンクが食い違う場合の優先順位は決めず、初回の表示と保存記録を照合する。

## 採用すると失うもの

原文を保存しなかった利用者の証拠不足は残る。原文の恒久ホスティング義務や、利用者が外部サイトを確認する義務を設ければ解決するとの案は採らない。

作成者 OpenAI Codex (ChatGPT) · AI-generated。独立した読解と採決は未実施。
