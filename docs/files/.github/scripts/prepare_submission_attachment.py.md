---
file: .github/scripts/prepare_submission_attachment.py
audience: ai, human (提出者), 監査人, 第三者全般
last-updated: 2026-12-29
canonical-ref: LICENSES/ACD-1.0.submission.md (SUBMISSION-TARGET / Canonical text) / LICENSES/FROZEN.md (FREEZE-DATA) / LICENSES/SUBMISSION-MATERIALS.md
---

# .github/scripts/prepare_submission_attachment.py

## What

現申請版の凍結した本文から、区切り線より下の bytes を plain text の添付ファイルへ取り出す。出す版・元ファイルの全文 SHA-256・添付の行数と語数と SHA-256 を照合してから保存する。

## Why

これまでの提出日の道具は添付の数値を表示するだけで、実際のファイルは手で作る必要があった。ヘッダを含める、別の版を添付する、改行を変えて保存するという受渡しの取り違えを、生成する経路で防ぐ。

## How

```sh
python3 .github/scripts/prepare_submission_attachment.py --check
python3 .github/scripts/prepare_submission_attachment.py --out-dir /path/to/attachments
python3 .github/scripts/prepare_submission_attachment.py --self-test
```

保存先は既に存在するリポジトリ外のディレクトリ。ファイル名は SUBMISSION-TARGET から決まり、手で版を指定しない。表示した添付 SHA-256 と Canonical text の値が一致するファイルを添付する。

## Constraints

- `declared_target` は提出日の添付検査と Check 472p でも使う。独立した1行の `SUBMISSION-TARGET` を1件だけ求め、文中の例や未完の追記を含む二重宣言では生成しない。入力の改行を含む添付本文の bytes には触れない。
- --check は保存しない。保存時は既存ファイル・symlink を上書きしない。一時ファイルの書込みが完了し、入力が途中で変わっていないことを確認してから、同じディレクトリ内で no-replace の link を作る。
- バイト列を正規化しない。元の全文 hash とヘッダを除いた添付 hash は別の値である。
- 添付の準備は送信可否の判断ではない。submission_gate と SUBMISSION-MATERIALS の提出日手順は別に満たす。メールの文面・送信・正式な読みの実行・状態更新は行わない。
- --self-test は合成 9.9 の入力だけを一時ディレクトリへ作る。実在する固定草案や門の入力を変更しない。

## Change impact

`canonical_text_row` と `declared_measurement` は提出日の検査、Check 472p の入口、EML 照合も使う。表の行は行頭の `|` から始め、字下げした写しも重複に数える。行数・語数・SHA-256 の組を訂正するときは古い組を消す。二つの組が同じ値でも、先の組の桁区切りだけが誤っていても止まる。整数は `5879` と `5,879` のどちらでもよい。

SUBMISSION-TARGET / FREEZE-DATA / Canonical text の形式を変更した場合は、この生成器と対照も同じ変更で直す。Check 489 が合成入力の30条件を実行する。

## Audience-specific notes

- 提出者: 作成された本文ファイルを添付する。コマンドの出力だけを貼る手順ではない。
- 監査人: 保存された添付の bytes と公開元の区切り線より下を直接比較できる。生成時点の全文と添付の hash は標準出力に出る。
