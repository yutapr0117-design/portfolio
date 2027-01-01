---
file: docs/architecture/acd-1.8-trials/verify18/05-rejection.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2027-01-01
canonical-ref: docs/architecture/acd-1.8-trials/verify18/05-rejection.md / docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
---

# docs/architecture/acd-1.8-trials/verify18/05-rejection.md

## What

条件を付けない拒絶の後に行う受諾を変更提案から分ける。対象は ACD 1.8 の検討中の条文（§4.2・§2.4）。ACD-VERIFY18-05、OpenAI Codex (ChatGPT) · AI-generated。

## Why

申出を維持する文を「別条件の提案」とだけ移すと、無条件の拒絶後に初めて配布する受け手の説明が欠ける。

## How

受諾が必要な場合に限定。甲は拒絶のみ、乙は有償なら受けると返答し、両者が後日同じ許容行為をした。

リポジトリ直下で `python3 -m doctest docs/architecture/acd-1.8-trials/verify18/05-rejection.md` を実行する。別の本文は環境変数 `ACD_TRIAL` で指定する。

## Constraints

未採用の比較案。法律家による審査はなく、条文や外部への投稿文には含めない。検査では空白を正規化した条文の一致だけを確かめる。

## Change impact

OSD 7・B1 の説明を更新する際に使う。条文が変わったら例の結論と転記先の文を読み直した後で照合値を更新する。

## Audience-specific notes

- ドシエ担当は C の英文案を main にそのまま当てず、実際の採用文を確認する。
- 読み手は二つのスナップショットの比較と独立した法的検証を区別する。
