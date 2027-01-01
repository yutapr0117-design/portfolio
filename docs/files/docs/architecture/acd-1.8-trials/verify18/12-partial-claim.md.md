---
file: docs/architecture/acd-1.8-trials/verify18/12-partial-claim.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2027-01-01
canonical-ref: docs/architecture/acd-1.8-trials/verify18/12-partial-claim.md / docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
---

# docs/architecture/acd-1.8-trials/verify18/12-partial-claim.md

## What

結合された商標請求のうち帰属省略だけに基づく部分を切り分ける。対象は ACD 1.8 の検討中の条文（§5.4・§2.5・§6.2）。ACD-VERIFY18-12、OpenAI Codex (ChatGPT) · AI-generated。

## Why

旧変更一覧は請求全体を単位とする。帰属省略と新たな出所表示を一つの請求にまとめると、例外が前者にまで広がる読みが残る。

## How

帰属を省いた再配布の停止と、箱に新しく付けた出所標章の使用停止を同時に求める。二つの根拠が不可分な請求とも比較する。

リポジトリ直下で `python3 -m doctest docs/architecture/acd-1.8-trials/verify18/12-partial-claim.md` を実行する。別の本文は環境変数 `ACD_TRIAL` で指定する。

## Constraints

未採用の比較案。法律家による審査はなく、条文や外部への投稿文には含めない。検査では空白を正規化した条文の一致だけを確かめる。

## Change impact

OSD 4・B6 の説明を更新する際に使う。条文が変わったら例の結論と転記先の文を読み直した後で照合値を更新する。

## Audience-specific notes

- ドシエ担当は C の英文案を main にそのまま当てず、実際の採用文を確認する。
- 読み手は二つのスナップショットの比較と独立した法的検証を区別する。
