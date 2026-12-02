---
file: LICENSES/rounds/2026-10-17-huggingface-hub-docs-licenses-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-08
canonical-ref: LICENSES/rounds/README.md (置き方の規約) / LICENSES/ACD-1.0.gap-measurements.md
---

# LICENSES/rounds/2026-10-17-huggingface-hub-docs-licenses-snapshot.txt

## What

Hugging Face Hub の文書「Licenses」（リポジトリのカードに書けるライセンスの識別子の一覧）の、2026-10-17 の取得物の逐語。

## Why

モデルやデータセットの公開先で ACD がどう表されるかを、一次資料で示す。

保存されたHubの文書は独自ライセンスを other で指定するときに、LICENSE の本文と license_name の指定を案内している。モデルカードの other だけから ACD の採用例を数えると他の独自ライセンスも含んでしまう。採用の根拠にする際は名前・版と同梱本文を照合する。 [保存資料の該当箇所](../../../../LICENSES/rounds/2026-10-17-huggingface-hub-docs-licenses-snapshot.txt#L100-L105)・[ACD-1.4 §16.1](../../../../LICENSES/ACD-1.4.txt#L635)。

## How

`MANIFEST.md` §11 の取得物を、先頭に最小限のヘッダを足して置いた。`----- begin verbatim -----` より下は無改変である。

## Constraints

無改変保存の場所なので本文を直さない（`rounds/README.md`）。

## Change impact

`ACD-1.0.gap-measurements.md` §1.151 がこの file に依拠する。

## Audience-specific notes

- **監査人**: 元の URL は hub-docs の main なので、取り直すと変わっている可能性がある。取得時刻と sha256 の先頭はヘッダに在る。
