---
file: docs/architecture/acd-1.8-trials/verify18/04-suspension.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2027-01-01
canonical-ref: docs/architecture/acd-1.8-trials/verify18/04-suspension.md / docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
---

# docs/architecture/acd-1.8-trials/verify18/04-suspension.md

## What

訴訟中の一時停止と倒産手続中の保護を同じ根拠で説明しない。対象は ACD 1.8 の検討中の条文（§4.1・§7.3・§2.4）。ACD-VERIFY18-04、OpenAI Codex (ChatGPT) · AI-generated。

## Why

1.7の問答は停止の明記を7.3独自の利点に数える。4.1の変更後にそのまま移すと、倒産以外の訴訟で保護が弱いように読める。

## How

利用者が第三者を提訴した半年だけ利用を止めるという主張と、管財人が約束の履行を止めるという主張を区別する。

リポジトリ直下で `python3 -m doctest docs/architecture/acd-1.8-trials/verify18/04-suspension.md` を実行する。別の本文は環境変数 `ACD_TRIAL` で指定する。

## Constraints

未採用の比較案。法律家による審査はなく、条文や外部への投稿文には含めない。検査では空白を正規化した条文の一致だけを確かめる。

## Change impact

B10・OSD 7 の説明を更新する際に使う。条文が変わったら例の結論と転記先の文を読み直した後で照合値を更新する。

## Audience-specific notes

- ドシエ担当は C の英文案を main にそのまま当てず、実際の採用文を確認する。
- 読み手は二つのスナップショットの比較と独立した法的検証を区別する。
