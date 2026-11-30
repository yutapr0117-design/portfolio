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

## How

モデルカードの license: other は、どの版の条件がどのファイルに及ぶかまでは示さない。Hub の案内に従って license_name と LICENSE で名称と本文を示した上で、重み・コード・別の条件で配る素材のうちどれに適用したかを版付きの通知で明示する。Hub の表示から OSI の承認状況は判断できない。 [保存資料の該当行](https://github.com/yutapr0117-design/portfolio/blob/2d3fa36c3ec2a0552859bf306677a5b07be0918b/LICENSES/rounds/2026-10-17-huggingface-hub-docs-licenses-snapshot.txt#L100-L105)。草案で対照する箇所は [1.5草案 §10.1](https://github.com/yutapr0117-design/portfolio/blob/2d3fa36c3ec2a0552859bf306677a5b07be0918b/LICENSES/ACD-1.5-DRAFT.txt#L404-L418) ／ [1.5草案 §10.2](https://github.com/yutapr0117-design/portfolio/blob/2d3fa36c3ec2a0552859bf306677a5b07be0918b/LICENSES/ACD-1.5-DRAFT.txt#L420-L432)。 [発行元の資料](https://huggingface.co/docs/hub/repositories-licenses)。

`MANIFEST.md` §11 の取得物を、先頭に最小限のヘッダを足して置いた。`----- begin verbatim -----` より下は無改変である。

## Constraints

無改変保存の場所なので本文を直さない（`rounds/README.md`）。

## Change impact

`ACD-1.0.gap-measurements.md` §1.151 がこの file に依拠する。

## Audience-specific notes

- **監査人**: 元の URL は hub-docs の main なので、取り直すと変わっている可能性がある。取得時刻と sha256 の先頭はヘッダに在る。
