---
file: docs/architecture/acd-1.8-trials/verify18/02-robot-operator.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2027-01-01
canonical-ref: docs/architecture/acd-1.8-trials/verify18/02-robot-operator.md / docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
---

# docs/architecture/acd-1.8-trials/verify18/02-robot-operator.md

## What

自動投稿の通知を設定した人と実際の運用者が異なる場合を区別する。対象は ACD 1.8 の検討中の条文（§1.11・§1.4・§10.4）。ACD-VERIFY18-02、OpenAI Codex (ChatGPT) · AI-generated。

## Why

設定画面の閲覧履歴を特許許諾込みの投稿通知の証拠に使うと、引継ぎ後に誰が見たかが抜ける。

## How

管理者Aが初回設定で通知を見た後、別法人Bが運用を引き継ぎ、同じボットで投稿。B自身に送信前に表示した場合と比べる。

リポジトリ直下で `python3 -m doctest docs/architecture/acd-1.8-trials/verify18/02-robot-operator.md` を実行する。別の本文は環境変数 `ACD_TRIAL` で指定する。

## Constraints

未採用の比較案。法律家による審査はなく、条文や外部への投稿文には含めない。検査では空白を正規化した条文の一致だけを確かめる。

## Change impact

B2・OSD 10 の説明を更新する際に使う。条文が変わったら例の結論と転記先の文を読み直した後で照合値を更新する。

## Audience-specific notes

- ドシエ担当は C の英文案を main にそのまま当てず、実際の採用文を確認する。
- 読み手は二つのスナップショットの比較と独立した法的検証を区別する。
