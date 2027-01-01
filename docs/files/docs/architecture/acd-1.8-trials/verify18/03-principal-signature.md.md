---
file: docs/architecture/acd-1.8-trials/verify18/03-principal-signature.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2027-01-01
canonical-ref: docs/architecture/acd-1.8-trials/verify18/03-principal-signature.md / docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
---

# docs/architecture/acd-1.8-trials/verify18/03-principal-signature.md

## What

本人が署名を採用する範囲と代理人の署名記録を分ける。対象は ACD 1.8 の検討中の条文（§10.4・§1.11）。ACD-VERIFY18-03、OpenAI Codex (ChatGPT) · AI-generated。

## Why

1.7の開示は送信者以外には署名の擬制がないと述べる。法人と代理人が別の意思を表示したときに、新しい字では結論が入れ替わり得る。

## How

社員が社の権限で送り、社員本人の分だけ適用を明示的に留保した。会社自身は留保していないとする。

リポジトリ直下で `python3 -m doctest docs/architecture/acd-1.8-trials/verify18/03-principal-signature.md` を実行する。別の本文は環境変数 `ACD_TRIAL` で指定する。

## Constraints

未採用の比較案。法律家による審査はなく、条文や外部への投稿文には含めない。検査では空白を正規化した条文の一致だけを確かめる。

## Change impact

B1・B2 の説明を更新する際に使う。条文が変わったら例の結論と転記先の文を読み直した後で照合値を更新する。

## Audience-specific notes

- ドシエ担当は C の英文案を main にそのまま当てず、実際の採用文を確認する。
- 読み手は二つのスナップショットの比較と独立した法的検証を区別する。
