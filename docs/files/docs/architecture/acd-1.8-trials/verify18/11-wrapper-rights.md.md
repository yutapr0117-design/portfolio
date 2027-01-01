---
file: docs/architecture/acd-1.8-trials/verify18/11-wrapper-rights.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2027-01-01
canonical-ref: docs/architecture/acd-1.8-trials/verify18/11-wrapper-rights.md / docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
---

# docs/architecture/acd-1.8-trials/verify18/11-wrapper-rights.md

## What

配布条件を自由に選ぶ根拠から提供者の別素材を外す。対象は ACD 1.8 の検討中の条文（§5.5・§4.3・§5.6）。ACD-VERIFY18-11、OpenAI Codex (ChatGPT) · AI-generated。

## Why

1.7-40は除外対象を三条だけに限る。このままでは1.8の配布条項を、提供者の別素材を一緒に再配布する根拠に使えてしまう。

## How

献呈済みのエンジンを含む提供者製の独自GUIを入手。エンジンを抽出して配る場合とGUIごと配る場合を比べる。

リポジトリ直下で `python3 -m doctest docs/architecture/acd-1.8-trials/verify18/11-wrapper-rights.md` を実行する。別の本文は環境変数 `ACD_TRIAL` で指定する。

## Constraints

未採用の比較案。法律家による審査はなく、条文や外部への投稿文には含めない。検査では空白を正規化した条文の一致だけを確かめる。

## Change impact

OSD 3・OSD 9 の説明を更新する際に使う。条文が変わったら例の結論と転記先の文を読み直した後で照合値を更新する。

## Audience-specific notes

- ドシエ担当は C の英文案を main にそのまま当てず、実際の採用文を確認する。
- 読み手は二つのスナップショットの比較と独立した法的検証を区別する。
