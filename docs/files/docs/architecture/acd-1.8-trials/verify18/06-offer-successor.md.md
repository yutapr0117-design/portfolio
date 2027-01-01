---
file: docs/architecture/acd-1.8-trials/verify18/06-offer-successor.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2027-01-01
canonical-ref: docs/architecture/acd-1.8-trials/verify18/06-offer-successor.md / docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
---

# docs/architecture/acd-1.8-trials/verify18/06-offer-successor.md

## What

承継人に代わって行う申出を取得した権利の範囲に限定する。対象は ACD 1.8 の検討中の条文（§4.2・§7.2・§1.3）。ACD-VERIFY18-06、OpenAI Codex (ChatGPT) · AI-generated。

## Why

1.7の変更一覧は7.2に列挙された人を一括で申出人としている。承継人が独自に持つ権利まで申出に含むかのように読める。

## How

会社が献呈者から一つの権利を取得し、同じ実装を覆う別の自社特許を保持していた。取得後に受け手が初めて受諾する。

リポジトリ直下で `python3 -m doctest docs/architecture/acd-1.8-trials/verify18/06-offer-successor.md` を実行する。別の本文は環境変数 `ACD_TRIAL` で指定する。

## Constraints

未採用の比較案。法律家による審査はなく、条文や外部への投稿文には含めない。検査では空白を正規化した条文の一致だけを確かめる。

## Change impact

B12・B7 の説明を更新する際に使う。条文が変わったら例の結論と転記先の文を読み直した後で照合値を更新する。

## Audience-specific notes

- ドシエ担当は C の英文案を main にそのまま当てず、実際の採用文を確認する。
- 読み手は二つのスナップショットの比較と独立した法的検証を区別する。
