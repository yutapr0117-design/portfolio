---
file: docs/architecture/acd-1.8-trials/verify18/10-outside-copy.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2027-01-01
canonical-ref: docs/architecture/acd-1.8-trials/verify18/10-outside-copy.md / docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
---

# docs/architecture/acd-1.8-trials/verify18/10-outside-copy.md

## What

別経路のコピーの利用報告を追加配信の条件にできるか検証する。対象は ACD 1.8 の検討中の条文（§5.6・§5.5・§5.1）。ACD-VERIFY18-10、OpenAI Codex (ChatGPT) · AI-generated。

## Why

利用報告の要求をサービスの統計取得とだけ説明すると、報告対象が利用者自身のコピーに及ぶ場面を取りこぼす。

## How

配布元が追加コピーを渡す前に、他のミラーから得たコピーの全実行履歴の提出を要求した。配布サーバー自身が転送量を集計するだけの場合と比べる。

リポジトリ直下で `python3 -m doctest docs/architecture/acd-1.8-trials/verify18/10-outside-copy.md` を実行する。別の本文は環境変数 `ACD_TRIAL` で指定する。

## Constraints

未採用の比較案。法律家による審査はなく、条文や外部への投稿文には含めない。検査では空白を正規化した条文の一致だけを確かめる。

## Change impact

OSD 8・OSD 9 の説明を更新する際に使う。条文が変わったら例の結論と転記先の文を読み直した後で照合値を更新する。

## Audience-specific notes

- ドシエ担当は C の英文案を main にそのまま当てず、実際の採用文を確認する。
- 読み手は二つのスナップショットの比較と独立した法的検証を区別する。
