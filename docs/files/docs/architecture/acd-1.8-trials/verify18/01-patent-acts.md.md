---
file: docs/architecture/acd-1.8-trials/verify18/01-patent-acts.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2027-01-01
canonical-ref: docs/architecture/acd-1.8-trials/verify18/01-patent-acts.md / docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
---

# docs/architecture/acd-1.8-trials/verify18/01-patent-acts.md

## What

製造だけ許諾できる特許で販売まで許すと読める回答を直す。対象は ACD 1.8 の検討中の条文（§1.7・§2.3・§2.5）。ACD-VERIFY18-01、OpenAI Codex (ChatGPT) · AI-generated。

## Why

1.7の共同特許の回答は権限の有無を請求項単位で答える。製造と販売で第三者への支払義務が違うと、一括した可否は両方向に誤る。

## How

同じ請求項の実施に当たる二行為を固定。製造だけは所定の全条件で無償許諾でき、販売の許諾だけに第三者への支払が生じる。

リポジトリ直下で `python3 -m doctest docs/architecture/acd-1.8-trials/verify18/01-patent-acts.md` を実行する。別の本文は環境変数 `ACD_TRIAL` で指定する。

## Constraints

未採用の比較案。法律家による審査はなく、条文や外部への投稿文には含めない。検査では空白を正規化した条文の一致だけを確かめる。

## Change impact

B7・B10 の説明を更新する際に使う。条文が変わったら例の結論と転記先の文を読み直した後で照合値を更新する。

## Audience-specific notes

- ドシエ担当は C の英文案を main にそのまま当てず、実際の採用文を確認する。
- 読み手は二つのスナップショットの比較と独立した法的検証を区別する。
