---
file: .github/scripts/read_archive_message_selftest.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: .github/scripts/read_archive_message.py / .github/scripts/checks_ci_verify.py
---

# .github/scripts/read_archive_message_selftest.py

## What

一時ディレクトリの合成月次写しを使い、原文抽出の実 CLI を子プロセスとして動かす自己対照。AI-generated。

## Why

原文の再シリアライズ、本文中の偽 ID、同じ ID の二通からの先勝ち選択は、出力がもっともらしく見えても所在の証拠を壊す。
関数単体の期待値だけでなく、利用者が受け取る stdout と stderr の実 bytes を確かめる。

## How

`python3 .github/scripts/read_archive_message_selftest.py` を実行する。Check 489 もこのコマンドを呼ぶ。
LF/CRLF、folded header、ID の大小文字、MIME 符号化、非 UTF-8、引用と署名、先頭/末尾の通について
stdout と byte/line 範囲・二つの SHA-256 を照合する。不一致/重複/壊れた mbox/不正入力は非 0 と空 stdout を要求する。

## Constraints

- 使う本文、差出人、ID、symlink の先はすべて合成 fixture。実際の私信を開かず、ネットワークを使わない。
- 全 fixture を実行前後の path→hash と比較する。原文を出せたことを読了や審査条件の充足へ数えない。
- 自己対照は抽出の対応範囲と保存契約を見る。全 mbox 方言の適合性や実アーカイブの全数取得は証明しない。

## Change impact

CLI の出力形式を変える場合、実際の原文 bytes と metadata の契約が保たれるかをここで確かめる。

## Audience-specific notes

- **監査人**: `--help` は検査を走らせず説明だけを返す。
