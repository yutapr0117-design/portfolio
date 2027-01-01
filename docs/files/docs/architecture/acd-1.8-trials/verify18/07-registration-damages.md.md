---
file: docs/architecture/acd-1.8-trials/verify18/07-registration-damages.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2027-01-01
canonical-ref: docs/architecture/acd-1.8-trials/verify18/07-registration-damages.md / docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
---

# docs/architecture/acd-1.8-trials/verify18/07-registration-damages.md

## What

登録書類への署名を怠った場合の損害を免責の一覧に反映する。対象は ACD 1.8 の検討中の条文（§7.6・§8.2）。ACD-VERIFY18-07、OpenAI Codex (ChatGPT) · AI-generated。

## Why

旧一覧の違反類型に7.6がない。登録の機会を失った場合に、署名の履行と損害の扱いを一緒にすると免責の変更を見落とす。

## How

依頼者が費用を負担し、非公開の身元の公表も不要。期限を徒過して登録ができなくなった場合と、今から署名が可能な場合を比べる。

リポジトリ直下で `python3 -m doctest docs/architecture/acd-1.8-trials/verify18/07-registration-damages.md` を実行する。別の本文は環境変数 `ACD_TRIAL` で指定する。

## Constraints

未採用の比較案。法律家による審査はなく、条文や外部への投稿文には含めない。検査では空白を正規化した条文の一致だけを確かめる。

## Change impact

B1・B2 の説明を更新する際に使う。条文が変わったら例の結論と転記先の文を読み直した後で照合値を更新する。

## Audience-specific notes

- ドシエ担当は C の英文案を main にそのまま当てず、実際の採用文を確認する。
- 読み手は二つのスナップショットの比較と独立した法的検証を区別する。
