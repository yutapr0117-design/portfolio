---
file: LICENSES/rounds/2026-12-10-au-acl-sch2-s29-1-m-s64-1-s64a-docx-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-10
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-10-au-acl-sch2-s29-1-m-s64-1-s64a-docx-snapshot.txt

## What

豪 Competition and Consumer Act 2010 の附則 2（Australian Consumer Law）の 29 条 (1)(m)、64 条 (1)、64A 条（全文）を、公式の登録（legislation.gov.au）の編纂版 168 号（2026-10-27）の第 4 巻の Word 版から、スクリプトで取り出して置いた。

## Why

5 回目の法域の読みの席 4 が記憶から引いた ACL 64A 条・29(1)(m) を、写しで確かめる。台帳の LH-12（免責）の行の、8.2(b) に「除外が無効でも制限は許される所での上限」が無いという指摘の法源。前の回は austlii が 403 で取れず、公式の HTML の頁は取得の道具には長すぎたので、巻ごとのファイルを使った。

## How

WebFetch が server の byte のまま保存した .docx から、標準ライブラリ（zipfile と正規表現）で word/document.xml の段落の文字を取り出した（モデルを通さない）。同じ巻の公式の PDF は repo の pdf_text.py が読めなかった（ToUnicode の割れ・--per-font で font 0）。

## Constraints

byte の写しではない（取り出したテキスト）。29 条は (1) の柱書と (m)、64 条は (1) だけ。献呈が「取引における供給」に当たり保証が掛かるかは、条文からは決まらない。

## Change impact

台帳 LH-12 の「読み手の記憶・写しは rounds/ に無い」の豪 ACL の部分は、この file で「写しが在る」へ直せる。

## Audience-specific notes

- **監査人**: 64A 条の上限は、家庭用でない物・役務に限り、買い手が「公正でも合理的でもない」と示せば外れる。席 4 の案（再供給に限る上限）は、この型の語に近い。
