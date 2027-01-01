---
file: docs/architecture/acd-1.8-trials/verify18/09-access-window.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2027-01-01
canonical-ref: docs/architecture/acd-1.8-trials/verify18/09-access-window.md / docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
---

# docs/architecture/acd-1.8-trials/verify18/09-access-window.md

## What

配信時間帯を絞るサービスと取得後の利用時間制限を分ける。対象は ACD 1.8 の検討中の条文（§5.5・§5.6・§4.2）。ACD-VERIFY18-09、OpenAI Codex (ChatGPT) · AI-generated。

## Why

転送速度だけを例にした旧説明では、同じ時間指定が提供側と利用側で異なることを検証できない。

## How

ダウンロードの提供を夜間に限定した場合と、取得済みのコピーを夜間しか実行させない場合。サービスが他者向けにWorkを実行しているとする。

リポジトリ直下で `python3 -m doctest docs/architecture/acd-1.8-trials/verify18/09-access-window.md` を実行する。別の本文は環境変数 `ACD_TRIAL` で指定する。

## Constraints

未採用の比較案。法律家による審査はなく、条文や外部への投稿文には含めない。検査では空白を正規化した条文の一致だけを確かめる。

## Change impact

OSD 5・OSD 6 の説明を更新する際に使う。条文が変わったら例の結論と転記先の文を読み直した後で照合値を更新する。

## Audience-specific notes

- ドシエ担当は C の英文案を main にそのまま当てず、実際の採用文を確認する。
- 読み手は二つのスナップショットの比較と独立した法的検証を区別する。
