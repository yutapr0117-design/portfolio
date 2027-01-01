---
file: docs/architecture/acd-1.8-trials/verify18/13-opt-out-unit.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2027-01-01
canonical-ref: docs/architecture/acd-1.8-trials/verify18/13-opt-out-unit.md / docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
---

# docs/architecture/acd-1.8-trials/verify18/13-opt-out-unit.md

## What

一括送信した二つの寄与の片方だけで特許を留保する。対象は ACD 1.8 の検討中の条文（§10.4・§1.11・§10.2）。ACD-VERIFY18-13、OpenAI Codex (ChatGPT) · AI-generated。

## Why

旧一覧の「その人の全部」が同じ人の他の提出物にも及ぶように読める。単位を送信回数で決めても、寄与の数が確定しない。

## How

別々の採否と対象を明示したパッチAとBを一通で送り、Aに限り特許を留保する。不可分な一件として送った場合と比べる。

リポジトリ直下で `python3 -m doctest docs/architecture/acd-1.8-trials/verify18/13-opt-out-unit.md` を実行する。別の本文は環境変数 `ACD_TRIAL` で指定する。

## Constraints

未採用の比較案。法律家による審査はなく、条文や外部への投稿文には含めない。検査では空白を正規化した条文の一致だけを確かめる。

## Change impact

B2・B7 の説明を更新する際に使う。条文が変わったら例の結論と転記先の文を読み直した後で照合値を更新する。

## Audience-specific notes

- ドシエ担当は C の英文案を main にそのまま当てず、実際の採用文を確認する。
- 読み手は二つのスナップショットの比較と独立した法的検証を区別する。
