---
file: docs/architecture/acd-1.8-trials/verify18/08-preventive-order.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2027-01-01
canonical-ref: docs/architecture/acd-1.8-trials/verify18/08-preventive-order.md / docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
---

# docs/architecture/acd-1.8-trials/verify18/08-preventive-order.md

## What

損害が生じる前の差止めと積極的履行の区別を戻す。対象は ACD 1.8 の検討中の条文（§8.2・§2.5・§5.1）。ACD-VERIFY18-08、OpenAI Codex (ChatGPT) · AI-generated。

## Why

1.7の一覧は履行を命ずる裁判だけを挙げる。再配布を禁ずる利用条件を出す直前の救済について新しい差が見えない。

## How

献呈者が翌日から再配布を禁じる契約を導入すると予告した。導入を止める命令と、既に生じた損害の賠償を分ける。

リポジトリ直下で `python3 -m doctest docs/architecture/acd-1.8-trials/verify18/08-preventive-order.md` を実行する。別の本文は環境変数 `ACD_TRIAL` で指定する。

## Constraints

未採用の比較案。法律家による審査はなく、条文や外部への投稿文には含めない。検査では空白を正規化した条文の一致だけを確かめる。

## Change impact

B1・OSD 1 の説明を更新する際に使う。条文が変わったら例の結論と転記先の文を読み直した後で照合値を更新する。

## Audience-specific notes

- ドシエ担当は C の英文案を main にそのまま当てず、実際の採用文を確認する。
- 読み手は二つのスナップショットの比較と独立した法的検証を区別する。
